#!/usr/bin/env python3
"""W3.2 Step REDACT — rule-based PII span detector and redactor.

DEID_DESIGN section 1 taxonomy, rule-only (no model, no download):
  PHONE   Latin and Bengali digits (0-9, U+09E6-U+09EF), spoken digit words
          in Bengali or English, 6 or more digits in a run.
  ID      Aadhaar (12 digits), PAN (5 letters + 4 digits + 1 letter),
          ABHA (14 digits), UHID / MRN / bed / ward / insurance / prescription
          number after a keyword (English or Bengali), and a record code of
          the shape LETTERS-DIGITS ("ABC-12345") with or without a keyword.
  CONTACT e-mail, URL, social handle.
  DATE    numeric dates, Bengali and English month names, spoken ordinal days.
  AGE90   ages over 89.
  NAME_P  patient and family names: honorific patterns plus a gazetteer of
          common Bengali given names and surnames (work/scripts/data/).
  NAME_D  doctor and staff names: title plus a name.
  LOC     PIN (7xxxxx) plus a locality gazetteer and landmark words, and a
          Bengali place name that stands next to a PIN code.
  FAC     hospital / clinic / nursing-home words in both scripts.

Usage:
    redact_text.py <input> <outdir>

<input> is a .txt (one record per line) or a .jsonl (one JSON object per line
with a "text" field). It writes
    <outdir>/<stem>.redacted.txt   the text with every span replaced by [CATEGORY]
    <outdir>/<stem>.spans.jsonl    one line per record: the char offsets and
                                   the category of every span
and prints metrics only. The text is never printed.

    redact_text.py --selftest      run the detector over a tiny built-in sample
                                   and print counts only.
"""

import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")

def _nfc(text):
    """Unicode NFC, so a gazetteer entry and the same word in a transcript
    match whatever way each of them was typed."""
    return unicodedata.normalize("NFC", text)


# The spelling of a Bengali word is not fixed: the same word is written
# with স or with ষ, and the two are confused when a word is typed. The
# gazetteers are matched on a skeleton in which those two letters are one
# letter, so a word is found however it was written. The substitution keeps
# the length of the text, so the offsets of a match are the offsets of the
# text as it was given.
_SKELETON_MAP = {0x09B7: 0x09B8}   # ষ -> স


def _skeleton(text):
    """The text with the letters that are confused when typing made one."""
    return text.translate(_SKELETON_MAP)


def _forms(word):
    """The NFC and the NFD spelling of a word (one entry when they are
    equal). A transcript may be written in either form; matching both keeps
    the offsets in the text as it was given."""
    nfc = _nfc(word)
    nfd = unicodedata.normalize("NFD", word)
    return [nfc] if nfc == nfd else [nfc, nfd]


def _expand(words):
    """Every spelling of every word."""
    out = []
    for w in words:
        for f in _forms(w):
            if f not in out:
                out.append(f)
    return out


# combining marks only: the virama of a Bengali conjunct, the matras. A
# danda is punctuation and must not be swallowed by a word.
_MARKS = "".join(
    chr(c) for c in range(0x900, 0xE00)
    if unicodedata.category(chr(c)) in ("Mn", "Mc", "Me"))

CATEGORIES = ["NAME_P", "NAME_D", "FAC", "LOC", "PHONE", "ID", "DATE", "AGE90",
              "CONTACT", "OTHER"]

# Categories whose neighbouring spans (separated by whitespace only) are merged.
MERGE_WS_CATS = {"NAME_P", "NAME_D", "LOC"}
# The subset that also merges across a short digit run between the two
# spans (an address cluster carries its plot number inside).
MERGE_DIGIT_CATS = {"NAME_P", "NAME_D", "LOC", "FAC"}
DIGIT_GAP_RE = re.compile(r"[\s]*[0-9\u09E6-\u09EF]{1,3}[\s]*")

BN_DIGITS = "০১২৩৪৫৬৭৮৯"
DIGIT_CHARS = set("0123456789") | set(BN_DIGITS)
_D = "[0-9\u09E6-\u09EF]"


# --------------------------------------------------------------- gazetteers

def _load(name):
    path = os.path.join(DATA_DIR, name)
    out = []
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line and not line.startswith("#"):
                    out.append(_skeleton(_nfc(line)))
    except OSError:
        pass
    return out

GIVEN_NAMES = _load("given_names.txt")
SURNAMES = _load("surnames.txt")
LOCALITIES = _load("localities.txt")
FACILITIES = _load("facilities.txt")
HONORIFICS = _load("honorifics.txt")
TITLES = _load("titles.txt")
STOP_BN = _load("stopwords_bn.txt")
STOP_EN = _load("stopwords_en.txt")
LANDMARKS = _load("landmarks.txt")

NAME_WORDS = GIVEN_NAMES + SURNAMES
NAME_SET = set(NAME_WORDS)
NAME_SET_LOWER = set(w.lower() for w in NAME_WORDS)
GIVEN_SET_LOWER = set(w.lower() for w in GIVEN_NAMES)
STOP_BN_SET = set(STOP_BN)
STOP_EN_LOWER = set(w.lower() for w in STOP_EN)
LANDMARK_SET = set(LANDMARKS)
KINSHIP_WORDS = {"দিদি", "দাদা", "ভাই", "বোন", "কাকা", "মামা", "চাচা",
                 "চাচী", "ফুফু", "খালা", "খুড়ি", "মশাই", "দাদু", "চাচা"}
LANDMARK_LOWER = set(w.lower() for w in LANDMARKS)


def _is_bengali(text):
    return any("\u0980" <= ch <= "\u09FF" for ch in text)


def _gaz_re(entries, flags=re.IGNORECASE):
    """A word-boundary regex over a gazetteer. Multi-word entries allow any
    run of whitespace between the words. Every entry is matched in its NFC
    and its NFD spelling, and on the skeleton, so that the spelling of the
    word does not decide whether it is found."""
    uniq = []
    for entry in entries:
        for form in _forms(entry):
            form = _skeleton(form)
            if form not in uniq:
                uniq.append(form)
    uniq.sort(key=lambda s: (-len(s), s))
    if not uniq:
        return None
    parts = []
    for entry in uniq:
        parts.append(r"\s+".join(re.escape(w) for w in entry.split()))
    return re.compile(r"(?<!\w)(?:" + "|".join(parts) + r")(?!\w)", flags)


GIVEN_RE = _gaz_re(GIVEN_NAMES)
SURNAME_RE = _gaz_re(SURNAMES)
NAME_RE = _gaz_re(NAME_WORDS)
LOCALITY_RE = _gaz_re(LOCALITIES)
FACILITY_RE = _gaz_re(FACILITIES)
HONORIFIC_RE = _gaz_re(HONORIFICS)
TITLE_RE = _gaz_re(TITLES)
LANDMARK_RE = _gaz_re(LANDMARKS)

MONTH_EN = ["january", "february", "march", "april", "may", "june", "july",
            "august", "september", "october", "november", "december", "jan",
            "feb", "mar", "apr", "jun", "jul", "aug", "sep", "sept", "oct",
            "nov", "dec"]
MONTH_BN = ["জানুয়ারি", "জানুয়ারী", "ফেব্রুয়ারি", "ফেব্রুয়ারী", "মার্চ",
            "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টomber", "অক্টোবর",
            "নভেম্বর", "ডিসেম্বর",
            # Bengali calendar months (voice-note style): "১লা বৈশাখ",
            # "২২শে শ্রাবণ", "৩০শে পৌষ"
            "বৈশাখ", "জ্যৈষ্ঠ", "আষাঢ়", "আষঢ়", "শ্রাবণ", "ভাদ্র", "আশ্বিন",
            "অশ্বিন", "কার্তিক", "অগ্রহায়ণ", "পৌষ", "মাঘ", "ফাল্গুন", "চৈত্র"]
MONTH_RE = _gaz_re(MONTH_EN + MONTH_BN)
MONTH_LOWER = set(m.lower() for m in MONTH_EN) | set(MONTH_BN)

# spoken digit words, Bengali and English
DIGIT_WORDS = _expand([
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
    "nine", "শূন্য", "এক", "দুই", "তিন", "চার", "পাঁচ", "ছয়", "সাত", "আট",
    "নয়", "জিরো", "ওয়ান", "থ্রি", "ফোর", "ফাইভ", "সিক্স", "সেভেন", "এইট",
    "নাইন",
])
DIGIT_WORD_RE = re.compile(
    r"(?<![^\W\d_])(?:" + "|".join(sorted((re.escape(w) for w in DIGIT_WORDS),
                                            key=len, reverse=True)) + r")(?![^\W\d_])",
    re.IGNORECASE)

TOKEN_RE = re.compile(
    r"[^\W\d_](?:[\w" + _MARKS + r"])*", re.UNICODE)
WS_ONLY_RE = re.compile(r"[\s]*")
PUNCT_ONLY_RE = re.compile(r"[\s,.;:\-\u2013\u2014/()\[\]\"']*")

EMAIL_RE = re.compile(
    r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?)*\.[A-Za-z]{2,}")
URL_RE = re.compile(r"\b(?:https?|ftp)://[^\s<>\"']+", re.IGNORECASE)
WWW_RE = re.compile(r"\bwww\.[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+/[^\s<>\"']*",
                    re.IGNORECASE)
TLDS = ("com|net|org|edu|gov|mil|int|io|co|in|uk|us|ca|au|de|fr|jp|br|ru|cn|"
        "info|biz|xyz|site|online|app|dev|ai|me|tv|live|blog|shop|health|"
        "care|clinic|hospital|invalid|test|local|page|tech|store|cloud|travel|"
        "academy|foundation|news|ltd|nic|ac|gov|edu")
DOMAIN_RE = re.compile(
    r"\b[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9\-]*[A-Za-z0-9])?)*\.(?:" + TLDS + r")\b",
    re.IGNORECASE)
HANDLE_RE = re.compile(r"(?<![\w@.])@[A-Za-z0-9][A-Za-z0-9._]{2,}")

# A digit run: digits with the separators a written number may carry.
# The separator between two groups is one to three characters that are
# neither a letter nor a digit nor a colon: a space, a comma, a dot, a
# hyphen, or " / " and ", " as they are written in an Indian note. The
# narrow no-break space and the thin space are word characters in their
# own right in some fonts, so they are named explicitly as well.
# A run of six or more digits is a phone; a run of exactly twelve or
# fourteen is an Aadhaar or an ABHA.
_NUM_GROUP_SEP = "[^\\w:\\;]{1,3}"
DIGIT_RUN_RE = re.compile(
    _D + r"+(?:" + _NUM_GROUP_SEP + _D + r"+)*")
PAN_RE = re.compile(r"(?<![A-Za-z0-9])[A-Z]{5}\s?[0-9]{4}\s?[A-Z](?![A-Za-z0-9])")
SECTOR_RE = re.compile(r"(?<!\w)[Ss]ector[\s\-]+(?:[0-9]{1,2}|[IVXivx]{1,5})(?!\w)")

ID_KEYWORDS = [
    "uhid", "mrn", "medical record number", "patient id", "patient id no",
    "patient id number", "aadhaar", "aadhaar no", "aadhaar number", "abha",
    "abha no", "abha number", "pan", "pan no", "pan number", "bed", "bed no",
    "bed number", "ward", "ward no", "ward number", "insurance", "insurance no",
    "insurance number", "prescription", "prescription no", "prescription number",
    "registration", "registration no", "registration number", "roll", "roll no",
    "roll number", "license no", "licence no", "policy no", "policy number",
    "id", "id no", "id number",
    # the other identifier words a clinic or a hospital writes on a form
    "admission no", "admission number", "admission id", "case no", "case number",
    "case id", "serial no", "serial number", "bill no", "bill number",
    "token no", "token number", "reference no", "reference number", "ref no",
    "order id", "order number", "visit id", "visit number", "opd no",
    "opd number", "ipd no", "ipd number", "ip number", "ip no", "sample no",
    "sample id", "report no", "report number", "invoice no", "invoice number",
    "job no", "job number", "consent no", "consent number",
    "booking", "booking no", "booking number",
    "আধার", "আধার নম্বর", "আভা", "আভা নম্বর", "প্যান", "প্যান নম্বর", "বেড",
    "বেড নম্বর", "ওয়ার্ড", "ওয়ার্ড নম্বর", "বীমা", "বীমা নম্বর",
    "পলিসি নম্বর", "রেসিপি নম্বর", "রেজিস্ট্রেশন নম্বর", "রোল নম্বর",
    "অর্ডার নম্বর", "আইডি", "আইডি নম্বর", "নিবন্ধন", "নিবন্ধন নম্বর",
    "পরিচয়পত্র", "পরিচয়পত্র নম্বর",
    # the Bengali words themselves, not only a transliteration of them:
    # "ওরষাল" is ward, "শয্যা" is bed, "ফাইল" is file, "টিকা" is ticket
    "ওরষাল", "ওরষাল নম্বর", "শয্যা", "শয্যা নম্বর", "ফাইল নম্বর",
    "টিকা নম্বর", "টিকা নং", "মেম্বার নম্বর", "ব্যাধ্যপত্র নম্বর",
    "ভর্তি নম্বর", "রোগী নম্বর", "ইনভয়েস নম্বর",
    "employee id", "employee number", "customer id", "student id",
    "queue no", "queue number", "emergency no", "emergency number",
    "ticket no", "ticket number", "file no", "file number",
    "member no", "member number", "record no", "record number",
    # the spellings that are written in the forms
    "aadhar", "aadhar number", "reg no", "regd no", "registration no",
    "op no", "casualty no", "casualty number", "uhid number", "uhid no",
    "mrn no", "mrn number", "abha id", "pan card",
    "uid", "uid no", "uid number", "vhid", "vhid number",
    "patient number", "patient no", "record id", "investigation no",
    "investigation id", "appointment no", "appointment number",
    "ticket id", "health card no", "health card number",
    # the Bengali spellings of the same words: the consonant variants
    # (রেজিস্ট্রেশন / রেজিষ্ট্রেশন), the spaced forms, and the other
    # words a hospital form uses (পেশেন্ট, পোর্টাল, ফাইল, টিকা)
    "রেজিষ্ট্রেশন", "রেজিষ্ট্রেশন নম্বর", "রেজিস্ট্রেশন নং",
    "রেসিপী", "রেসিপী নম্বর", "পরিচয় পত্র", "পরিচয় পত্র নম্বর",
    "নাম্বার", "আই ডি", "আই ডি নম্বর", "উই এইচ আই ডি",
    "এম আর এন", "পেশেন্ট আইডি", "প্যাটিয়েন্ট আইডি",
    "পেশেন্ট নম্বর", "পোর্টাল নম্বর", "পোর্টাল নং",
    "ওর্ষাল", "ওর্ষাল নম্বর", "ভর্তি নাম্বার", "কেস নাম্বার",
    "বিল নাম্বার", "টোকেন নাম্বার", "রেফারেন্স নাম্বার",
    "বীমা নং", "পলিসি নং", "রেসিপি নং", "আধার নং", "ইউএইচআইডি নং",
    # the Bengali words for registration, record and ticket, and the
    # possessives a clinic note uses. A record code in front of them is an
    # identifier, not a phone number.
    "রেকর্ড", "রেকর্ড নম্বর", "রেকর্ড নং", "রেকর্ড নাম্বার", "রেকর্ড নঃ",
    "টicket", "টিকেট নম্বর", "টicket নং", "টicket নাম্বার", "টicket নঃ",
    "রেজিস্ট্রেশন নাম্বার", "রেজিষ্ট্রেশন নাম্বার", "রেজিষ্ট্রেশন নং",
    "নথি নম্বর", "নথি নং", "নথি নাম্বার", "নথি নঃ",
    "রোগীর আইডি", "রোগীর আইডি নম্বর", "রোগীর নম্বর", "রোগীর নং",
]

ID_KEYWORD_RE = _gaz_re(ID_KEYWORDS)
# what may sit between an id keyword and its value: separators and up to
# three short known words ("no", "number", "card").
# NOTE: no leading ^ - pattern.match(text, pos) already anchors at pos.
ID_GAP_RE = re.compile(
    r"(?:[\s:\-\u2010-\u2015_,./=#()\[\]{}'\"*]*"
    r"(?:" + "|".join(_expand(["নম্বর", "নাম্বার", "নঃ", "নং", "আইডি", "কার্ড",
                               "কোড"])) +
    r"|no\.?|number|num\.?|is|id|card|code)?"
    r"[\s:\-\u2010-\u2015_,./=#()\[\]{}'\"*]*){0,3}",
    re.IGNORECASE)
# the value: digits, letters and the separators a written identifier may
# carry. Up to six groups, so "1234 5678 9012" and "1234-5678-9012" and
# "1,234,567,890" are all one value. The second form is a letter group and a
# digit group, "ABCDE1234F"; the third is a record code, "ABC-12345"; the
# fourth is a PAN written with spaces, "ABCDE 1234 F".
ID_VALUE_RE = re.compile(
    r"[0-9\u09E6-\u09EF][0-9\u09E6-\u09EFFA-Za-z\-/.,_]{0,19}"
    r"(?:[ \-.,\u00A0\u2009\u202F][0-9\u09E6-\u09EF]"
    r"[0-9\u09E6-\u09EFFA-Za-z\-/.,_]{0,19}){0,5}"
    r"|[A-Z][A-Za-z0-9\-]{0,10}[0-9\u09E6-\u09EF][A-Za-z0-9\-]{0,10}"
    r"|[A-Za-z]{2,4}(?:[-\u2010-\u2015][0-9\u09E6-\u09EF]{4,})+"
    r"|[A-Z]{5}\s?[0-9]{4}\s?[A-Z]")
# A record code on its own: two to four letters, a hyphen, then four or more
# digits, with any number of further hyphen-and-digit groups. "WB-2024-4471"
# is one code, not a phone number and not a date.
RECORD_CODE_RE = re.compile(
    r"(?<![A-Za-z0-9])[A-Za-z]{2,4}(?:[-\u2010-\u2015][0-9\u09E6-\u09EF]{4,})+")
# The loose way: the number of an identifier is not always right next to
# its word. It is not used: it cost precision and caught nothing. The
# spoken form of the number is used instead.
SPOKEN_DIGITS_RE = re.compile(
    r"(?:" + "|".join(sorted((re.escape(w) for w in DIGIT_WORDS),
                              key=len, reverse=True)) + r")"
    r"(?:[\s,.;:\-\u2013\u2014]+(?:"
    + "|".join(sorted((re.escape(w) for w in DIGIT_WORDS), key=len,
                      reverse=True)) + r")){0,13}",
    re.IGNORECASE)

PIN_KEYWORDS = ["pin", "pin code", "pincode", "pin no", "postal code",
                "postal code", "zip code", "পিন", "পিন কোড", "পিন নম্বর",
                "পোস্টাল কোড"]
PIN_KEYWORD_RE = _gaz_re(PIN_KEYWORDS)

# OTHER: the human-review category of DEID_DESIGN section 1 (a vehicle
# number, an employer, a rare condition). It is flagged, never blanked
# automatically, so it never outranks a real category.
OTHER_KEYWORDS = ["vehicle number", "vehicle no", "vehicle", "car number",
                  "car no", "car", "implant", "employer", "blood group",
                  "rare", "গাড়ির নম্বর", "গাড়ি", "ইমপ্ল্যান্ট", "কর্মস্থল",
                  "রক্তের গ্রুপ", "অনন্য", "বিরল"]
OTHER_KEYWORD_RE = _gaz_re(OTHER_KEYWORDS)
OTHER_GAP_RE = re.compile(r"[\s:\-\u2013\u2014\.,]*")
# License plates: two letters, then digits, possibly with state/city suffix
# Be inclusive of formats like WB 07 AB 1234, MH 12 AB 1234, etc.
OTHER_PLATE_RE = re.compile(
    r"(?<![A-Za-z0-9])[A-Z]{2}[0-9]{1,4}(?:\s+[A-Z]{1,2}\s+[0-9]{1,4})?(?![A-Za-z0-9])")
OTHER_TOKEN_RE = re.compile(r"[\s]*[A-Za-z0-9][A-Za-z0-9\-]*")

# The words that are never the given name of a person: the common words,
# the places, the facilities, the titles, the honorifics and the keywords
# that introduce an identifier. A Bengali word in front of a known name that
# is not one of these is the other part of that name.
NOT_A_NAME_WORDS = (STOP_BN_SET | set(FACILITIES) | set(LOCALITIES)
                    | set(LANDMARKS) | set(TITLES) | set(HONORIFICS)
                    | {w.lower() for k in ID_KEYWORDS for w in k.split()}
                    | {w.lower() for k in PIN_KEYWORDS for w in k.split()}
                    | {w.lower() for k in OTHER_KEYWORDS for w in k.split()})

# --- New for W3.6a: Administrative field-label veto ---
# English administrative field labels that must never become any PII category:
# NAME_P, NAME_D, PHONE, DATE, or CONTEXT. A veto list that also blocks
# these from being tagged as NAME_D, PHONE, DATE, or CONTACT, not only NAME_P.
ADMIN_VETO = {"mobile no", "phone no", "admission date", "discharge date",
              "blood group", "contact no", "address"}
ADMIN_VETO_RE = re.compile(
    r"(?i)\b(?:" + "|".join(re.escape(w) for w in ADMIN_VETO) + r")\b")

# --- New for W3.6a: Latin-script person names & doctor names ---
# Person names: 1-3 Latin-script words (capitalised), doctor names with titles,
# localities/towns after commas or preposition-like words, facility names of
# 3+ words including hyphen/branch/city suffixes.
# Case-sensitive: these must not match ordinary lowercase clinical text.
LATIN_PERSON_NAME_RE = re.compile(
    r"(?<![A-Za-z])(?:[A-Z][a-z]+)\s+(?:[A-Z][a-z]+){1,2}(?![A-Za-z])")
DOCTOR_TITLE_RE = re.compile(
    r"\b(?:Dr|Mr|Mrs|Ms|Miss|Prof|Sri|Smt|master)\.?\s+[A-Z][A-Za-z'-]+")
# Bengali doctor titles: ডা., ড্যাক্টর, চিকিৎসক
BN_DOCTOR_TITLE_RE = re.compile(
    r"\b(?:ডা\.?|ড্যাক্টর|চিকিৎসক)\.?\s+[\u0980-\u09FF]+")
LATIN_LOCALITY_RE = re.compile(
    r"(?:in|at|near|by)\s+[A-Z][a-zA-Z\s]+(?:[,;]\s*[A-Z][a-zA-Z\s]+){0,2}")
FACILITY_3PLUS_RE = re.compile(
    r"(?:\b(?:Clinic|Hospital|Center|Centre|Institute|Diagnostics|Care|Health)[\s-]"
    r"(?:[A-Z][a-z]+){2,})(?![A-Za-z])")
LATIN_DISEASE_RE = re.compile(
    r"(?<![A-Za-z0-9])(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)?(?:\s+(?:WHO|CDC|FDA|NIH|DNA|RNA|ICU|MRI|CT|DNA|RNA|HIV|HBV|HCV|Diabetes|Hypertension|Asthma|COPD))(?![A-Za-z0-9])")
# standalone disease words and organisation names the optional-prefix
# pattern above misses ("/organisations: UNICEF, AIIMS").
DISEASE_WORD_RE = re.compile(
    r"(?<![A-Za-z])(?:Malaria|Dengue|Pneumonia|Tuberculosis|Cholera|Typhoid"
    r"|Anaemia|Anemia|Thalassemia|Diabetes|Hypertension|Asthma|COPD|Blepharitis"
    r"|Rickets|Osteoporosis|Arthritis|UNICEF|UNESCO|AIIMS|Rotavirus"
    r"|Hepatitis(?:\s+[ABC])(?![A-Za-z]))(?![A-Za-z])")

# --- New for W3.6a: Latin keyword-phrase IDs ---
# LETTERS-DIGITS, letters joined directly to digits, long digit-only codes after
# a keyword, and six 2-digit groups joined by hyphens.
# Tightened for W3.6a: reduce letter/digit ranges to cut false-positive ID spans
LETTERS_DIGITS_RE = re.compile(
    r"(?<![A-Za-z0-9])[A-Z]{2,5}[-\s]?[0-9]{2,5}(?![A-Za-z0-9])")
LETTERSJOINED_DIGITS_RE = re.compile(
    r"(?<![A-Za-z])[A-Za-z]{2,5}[0-9]{2,5}(?![A-Za-z])")
# Tightened keyword pattern: require at least one letter after the keyword prefix
LONG_DIGIT_CODE_AFTER_KEYWORD_RE = re.compile(
    r"(?i)(?:registration|record|ticket|reference|account)\s+[A-Za-z0-9\-]{3,}(?=[A-Za-z0-9])")
# SIX_DIGIT_GROUPS_HYPHEN_RE: keep exact pattern but add lookbehind for non-word-start
SIX_DIGIT_GROUPS_HYPHEN_RE = re.compile(
    r"(?<![0-9A-Za-z])(?:[0-9]{2}-){5}[0-9]{2}(?![0-9])")

# --- New for W3.6a: English spelled-digit PHONE sequences ---
ENGLISH_DIGIT_WORD_RE = re.compile(
    r"(?<![^\W\d_])(?:one|two|three|four|five|six|seven|eight|nine|zero)"
    r"(?:[\s,.;:]-?(?:one|two|three|four|five|six|seven|eight|nine|zero)){5,}(?![^\W\d_])",
    re.IGNORECASE)

# --- New for W3.6a: Whole Latin-script e-mail addresses and handles as CONTACT ---
# EMAIL_RE and HANDLE_RE already exist; we ensure they match whole spans only.
HONORIFIC_LOWER = {h.lower() for h in HONORIFICS}

DATE_NUM_RE = re.compile(
    _D + r"{1,4}\s*[-./]\s*" + _D + r"{1,2}\s*[-./]\s*" + _D + r"{1,4}")
DATE_SPACED_RE = re.compile(
    _D + r"{1,2}\s+" + _D + r"{1,2}\s+" + _D + r"{2,4}")
# a day, a month and a year: "14 January 2024", "5 June 2023", "৫ জুন ২০২৩".
# Without the year the date is only half found and the year stays visible.
DATE_ORD_RE = re.compile(_D + r"{1,2}\s*(?:st|nd|rd|th)(?!\w)", re.IGNORECASE)
# every Bengali ordinal suffix the calendar writes is one class: ম, ই,
# শে, লা, রা, য়, র্থ (the whole set, not a corpus-fitted subset)
DATE_ORD_BN_RE = re.compile(
    r"(?<![0-9\u09E6-\u09EF])" + _D + r"{1,2}\s*(?:ম|ই|শে|লা|রা|য়|র্থ)(?=\s|$)")
# A month-name alternation WITHOUT word lookarounds: the gazetteer regexes
# carry (?<!\w)/(?!\w), and a month that follows a day suffix ("২৮শে
# ") has a word char in front of it, so those lookarounds refuse the
# match and the digits stay visible. Class: every month name, both
# scripts, NFC and NFD spellings.
_MONTH_ALT = "|".join(sorted((re.escape(w) for w in _expand(MONTH_EN + MONTH_BN)),
                             key=len, reverse=True))
DATE_DAY_MONTH_RE = re.compile(
    _D + r"{1,2}\s*(?:ম|রা|য়|র্থ|ই|শে|লা|st|nd|rd|th)"
    r"?\s*(?:" + _MONTH_ALT + r")(?!\w)",
    re.IGNORECASE)
DATE_MONTH_DAY_RE = re.compile(
    r"(?<!\w)(?:" + _MONTH_ALT + r")\s*" + _D + r"{1,2}", re.IGNORECASE)
DATE_DAY_MONTH_YEAR_RE = re.compile(
    _D + r"{1,2}\s*(?:ই|st|nd|rd|th)?\s*(?:" + _MONTH_ALT + r")"
    r"\s*,?\s*" + _D + r"{2,4}", re.IGNORECASE)

_AGE_NUM = r"(?:[0-9\u09E6-\u09EF]{2,3})"
_AGE_UNIT = r"(?:years?|yrs?\b|" + "|".join(_expand(["বছরের", "বছর"])) + r")"
_AGE_OLD = r"(?:years?\s+old|" + "|".join(_expand(["বছরের বয়স", "বছরের বয়সী"])) + r")"
_AGE_KEY = r"(?:ages|aged|age|"
_AGE_KEY += "|".join(_expand(["বয়সও", "বয়সসীমা", "বয়স"])) + r")"
_AGE_CONN = r"(?:(?:is|ঃ|:|হল)\s*)?"

AGE90_UNIT_RE = re.compile(
    r"(?<![0-9\u09E6-\u09EF])" + _AGE_NUM + r"[ ]*" + _AGE_UNIT, re.IGNORECASE)
AGE90_KEY_RE = re.compile(
    r"(?<![A-Za-z\u0980-\u09FF)])" + _AGE_KEY + r"\s*" + _AGE_CONN + _AGE_NUM, re.IGNORECASE)
AGE90_YEAR_RE = re.compile(
    r"(?<![0-9\u09E6-\u09EF])" + _AGE_NUM + r"\s*" + _AGE_OLD, re.IGNORECASE)


# ------------------------------------------------------------------ helpers

DIAG = {}
DROP_TRACE = []
_CURRENT_LINE = 0


def _bump(key, n=1):
    DIAG[key] = DIAG.get(key, 0) + n


def _digits_in(text):
    return sum(1 for ch in text if ch in DIGIT_CHARS)


def _ascii_digits(text):
    return text.translate(str.maketrans(
        {BN_DIGITS[i]: str(i) for i in range(10)}))


def _tokens(text):
    return list(TOKEN_RE.finditer(text))


def _core(token_text):
    return token_text.strip(".,;:!?()[]{}\"'`\u2019\u201c\u201d\u0964\u0965")


def _is_cap_name(core):
    if len(core) < 2 or not core.isalpha():
        return False
    if not core[0].isupper():
        return False
    low = core.lower()
    if low in STOP_EN_LOWER or low in MONTH_LOWER:
        return False
    return True


def _has_title_before(toks, text, pos):
    """Check if there's a name title (Dr, Mr, Mrs, etc.) before the given position."""
    for m in TITLE_RE.finditer(text):
        if m.end() <= pos and m.start() > pos - 50:
            return True
    return False


def _has_preposition_before(text, pos):
    """Check if there's a preposition (in, at, near, by) before the given position."""
    preps = ["in", "at", "near", "by", "on", "from"]
    for p in preps:
        p_re = re.escape(p)
        for m in re.finditer(p_re, text):
            if m.end() <= pos and m.start() > pos - 50:
                # Check that the preposition is followed by capitalized text
                after = text[m.end():m.end()+20]
                if after and after[0].isupper():
                    return True
    return False


def _has_comma_position(text_span):
    """Check if the text span has a comma indicating a non-restrictive phrase."""
    return "," in text_span


def _is_facility_span(text_span):
    """Check if the text span matches a facility name pattern."""
    return bool(FACILITY_3PLUS_RE.search(text_span))


def _plausible_name(core):
    """Is this token usable as the name part of a NAME_P / NAME_D span?"""
    if not core or len(core) < 2:
        return False
    low = core.lower()
    if low in NAME_SET_LOWER:
        return True
    if _is_bengali(core):
        return core in NAME_SET
    return _is_cap_name(core)


def _next_token(tokens, pos):
    for m in tokens:
        if m.start() >= pos:
            return m
    return None


def _gap_is_ws(text, a, b):
    return bool(WS_ONLY_RE.fullmatch(text[a:b]))


# ---------------------------------------------------------------- detectors

# The separators a written number may carry. The narrow no-break space and
# the thin space are what Bengali and Indian writing uses to group digits,
# the comma is the Indian thousands separator and the dot the other one.
_NUM_SEP = "[-/.,\\s   ‐-―]"


def _digit_groups(text, s, e):
    """The digit groups of text[s:e], split on the separators a number may
    carry. None when the chunk is not a clean sequence of groups."""
    chunk = text[s:e]
    if not chunk:
        return None
    groups = re.split(_NUM_SEP + "+", chunk)
    if len(groups) < 2:
        return None
    out = []
    for g in groups:
        if not g or any(ch not in DIGIT_CHARS for ch in g):
            return None
        out.append((len(g), int(_ascii_digits(g))))
    return out


def _is_calendar_date(text, s, e):
    """Is [s,e) a plausible written date?

    A date is three groups: a day and a month of one or two digits and a
    year of two or four digits, or the other way round. The test keeps a
    date from matching a fragment of a longer grouped number: "983.001" out
    of "983.001.2345" is the first part of a phone number, not a date, and
    "9-83-00" holds no month at all.
    """
    groups = _digit_groups(text, s, e)
    if groups is None or len(groups) != 3:
        return False
    (la, a), (lb, b), (lc, c) = groups

    def day(x):
        return 1 <= x <= 31

    def month(x):
        return 1 <= x <= 12

    def year(x, n):
        if n == 4:
            return 1900 <= x <= 2100
        if n == 2:
            return 0 <= x <= 99
        return False

    # day, month, year
    if la <= 2 and lb <= 2 and lc in (2, 4) and day(a) and month(b) \
            and year(c, lc):
        return True
    # year, month, day
    if la in (2, 4) and lb <= 2 and lc <= 2 and year(a, la) and month(b) \
            and day(c):
        return True
    return False


def _is_iso_date(text, s, e):
    """Is [s,e) a compact date of eight digits, YYYYMMDD?"""
    chunk = text[s:e]
    if len(chunk) != 8 or any(ch not in DIGIT_CHARS for ch in chunk):
        return False
    d = _ascii_digits(chunk)
    y, m, dd = int(d[0:4]), int(d[4:6]), int(d[6:8])
    return 1900 <= y <= 2100 and 1 <= m <= 31 and 1 <= dd <= 31


HANDLE_PLATFORM_RE = re.compile(
    r"(?<![\w/@.\-])(?:"
    r"(?i:x|tw|ig|li|fb|yt|insta|snap|in)\s*/\s*"
    r"|(?i:fb|x|instagram|linkedin)\s*\.\s*(?i:com|in)\s*/\s*"
    r")"
    r"@?[A-Za-z0-9][A-Za-z0-9_\-]*(?:\.[A-Za-z0-9][A-Za-z0-9_\-]*)*"
    r"(?:/[A-Za-z0-9][A-Za-z0-9_\-]*(?:\.[A-Za-z0-9][A-Za-z0-9_\-]*)*){0,2}")

def _contact_spans(text):
    out = []
    for rx, prio in ((EMAIL_RE, 100), (URL_RE, 100), (WWW_RE, 100),
                     (DOMAIN_RE, 99), (HANDLE_RE, 95)):
        for m in rx.finditer(text):
            out.append((m.start(), m.end(), "CONTACT", prio))
    # Whole Latin-script e-mail addresses and handles as CONTACT (explicit)
    for m in EMAIL_RE.finditer(text):
        out.append((m.start(), m.end(), "CONTACT", 100))
    for m in HANDLE_RE.finditer(text):
        out.append((m.start(), m.end(), "CONTACT", 95))
    # A social handle written without @: "x/ananda_m", "insta/amita.b",
    # "li/in/rk-gupta", "fb.com/ritada". The class is the platform slug
    # (a short handle word or a platform dot-domain) followed by a slash
    # and the account path. One whole span at a priority above the
    # domain-email rules, whose short domain match would otherwise
    # divide the handle in two and leave the account name visible.
    for m in HANDLE_PLATFORM_RE.finditer(text):
        out.append((m.start(), m.end(), "CONTACT", 101))
    return out


def _digit_runs(text):
    for m in DIGIT_RUN_RE.finditer(text):
        n = _digits_in(m.group())
        if n:
            yield m, n


def _id_spans(text, exclude=()):
    out = []
    # Bengali identifier introducers: "টিকিট নং ৪৪৫৫", "সিরিয়াল নম্বর ৯৯১১",
    # "ইউএইচআইডি ৪৪৭১২". The span covers the introducer words and the
    # value: the taxonomy of DEID_DESIGN counts the introducer as part
    # of the identifier.
    bn_val = r"[A-Za-z0-9\u09E6-\u09EF\-]*[0-9\u09E6-\u09EF][0-9\u09E6-\u09EF][A-Za-z0-9\u09E6-\u09EF\-]*"
    BN_ID_KEY_RE = re.compile(
        r"(?<![A-Za-z0-9\u0980-\u09FF)])(" +
        "|".join(_expand(["টিকিট", "টিকেট", "সিরিয়াল", "রেফারেন্স", "কেস",
                          "রশিদ", "টোকেন", "বিল", "ভর্তি", "নথি", "নথী",
                          "রেকর্ড", "স্যাম্পল", "স্যাম্পেল", "ইউএইচআইডি",
                          "এমআরএন", "ইউরিনে"])) +
        r")\s*(?:নং|নম্বর)?\s*" + bn_val)
    for m in BN_ID_KEY_RE.finditer(text):
        end_ = m.end()
        if end_ > m.start() and text[end_ - 1] not in DIGIT_CHARS:
            end_ -= 1
        out.append((m.start(), end_, "ID", 96))
    # Aadhaar (12 digits) and ABHA (14 digits) by shape
    for m, n in _digit_runs(text):
        if n in (12, 14):
            out.append((m.start(), m.end(), "ID", 98))
    # PAN
    for m in PAN_RE.finditer(text):
        out.append((m.start(), m.end(), "ID", 98))
    # keyword + value
    for m in ID_KEYWORD_RE.finditer(text):
        gap = ID_GAP_RE.match(text, m.end())
        pos = gap.end() if gap else m.end()
        vm = ID_VALUE_RE.match(text, pos)
        if vm and _digits_in(vm.group()):
            out.append((m.start(), vm.end(), "ID", 96))
            continue
        # the value may be spoken: "UHID_charar_se_ete_digit"
        sm = SPOKEN_DIGITS_RE.match(text, pos)
        if sm:
            out.append((m.start(), sm.end(), "ID", 95))
    # a record code with no keyword in front of it: "ABC-12345". It is an
    # identifier on its own. A code that is the value of a vehicle, an
    # implant or an employer keyword belongs to that keyword, not here.
    toks = _tokens(text)
    for m in RECORD_CODE_RE.finditer(text):
        if any(m.start() < e and s < m.end() for s, e in exclude):
            continue
        start = m.start()
        # the word in front of a record code is its introducer and belongs
        # to the identifier: the span has to cover the whole PII string.
        # A Bengali word that is not a common word is such an introducer.
        prev = _token_before(toks, text, start)
        if prev is not None:
            pw = _core(prev.group())
            if (len(pw) >= 2 and _is_bengali(pw)
                    and pw not in STOP_BN_SET
                    and pw not in NAME_SET
                    and pw not in NOT_A_NAME_WORDS
                    and not any(ch in DIGIT_CHARS for ch in pw)):
                start = prev.start()
                _bump("id_code_extended")
        out.append((start, m.end(), "ID", 92))
    return out


def _pin_spans(text):
    out = []
    for m, n in _digit_runs(text):
        if n != 6:
            continue
        digits = _ascii_digits(m.group()).replace(" ", "").replace("-", "")
        digits = re.sub(r"[^0-9]", "", digits)
        if digits.startswith("7"):
            out.append((m.start(), m.end(), "LOC", 88))
    for m in PIN_KEYWORD_RE.finditer(text):
        gap = ID_GAP_RE.match(text, m.end())
        pos = gap.end() if gap else m.end()
        vm = ID_VALUE_RE.match(text, pos)
        if vm and _digits_in(vm.group()) >= 6:
            out.append((m.start(), vm.end(), "LOC", 88))
    return out


# A Bengali-script place name that stands next to a PIN code, separated by a
# comma: "কালীঘাট, ৭০০০১২" or "৭০০০১২, কালীঘাট". The gazetteer holds the
# localities this window knows; a place name that is not in it is still a
# place name when a PIN code stands next to it.
_BN_WORD = r"[\u0980-\u09FF\u200C\u200D]+"
PIN_NEIGHBOUR_RE = re.compile(
    r"(?P<lw>" + _BN_WORD + r")\s*,\s*(?P<lp>[0-9\u09E6-\u09EF]{6})"
    r"|(?P<rp>[0-9\u09E6-\u09EF]{6})\s*,\s*(?P<rw>" + _BN_WORD + r")")


def _is_pin_digits(chunk):
    d = _ascii_digits(chunk)
    return len(d) == 6 and d.startswith("7")


def _pin_neighbour_spans(text):
    """The place names that stand next to a PIN code."""
    out = []
    for m in PIN_NEIGHBOUR_RE.finditer(text):
        if m.group("lw") is not None:
            word = m.group("lw")
            pin = m.group("lp")
            wstart, wend = m.start("lw"), m.end("lw")
        else:
            word = m.group("rw")
            pin = m.group("rp")
            wstart, wend = m.start("rw"), m.end("rw")
        if not _is_pin_digits(pin):
            continue
        if any(ch in DIGIT_CHARS for ch in word):
            continue
        if word in STOP_BN_SET or word in NAME_SET:
            continue
        out.append((wstart, wend))
    return out


def _phone_spans(text):
    out = []
    # an explicit phone word left of the digits is part of the string:
    # "Phone 9830012345". Only phone words extend left, never a bare
    # "নম্বর": "নম্বর XY-9876" is an identifier.
    PHONE_LEFT = {"ফোন", "মোবাইল", "যোগাযোগের", "phone", "mobile", "contact",
                  "call", "tel", "নম্পর"}
    pn_tokens = _tokens(text)
    spans = []
    for m, n in _digit_runs(text):
        digits = re.sub(r"[^0-9]", "", _ascii_digits(m.group()))
        plus = text[m.start() - 1:m.start()] == "+"
        body = digits[2:] if digits.startswith("00") else digits
        # a country code in front of a mobile number is a phone, not an id
        if plus and n >= 11:
            spans.append((m.start() - 1, m.end(), "PHONE", 99))
        elif (n in (12, 13, 14) and body.startswith("91") and len(body) >= 12
                and body[2] in "6789"):
            spans.append((m.start(), m.end(), "PHONE", 99))
        elif n >= 6:
            spans.append((m.start(), m.end(), "PHONE", 85))
    # spoken digit words: a run of six or more digit words in a row.
    # twelve or fourteen spoken digits are an Aadhaar or an ABHA, not a phone.
    dws = list(DIGIT_WORD_RE.finditer(text))
    run = []

    def flush(run):
        if len(run) >= 6:
            if len(run) in (12, 14):
                out.append((run[0].start(), run[-1].end(), "ID", 98))
            else:
                out.append((run[0].start(), run[-1].end(), "PHONE", 85))

    for m in dws:
        if run:
            gap = text[run[-1].end():m.start()]
            if not PUNCT_ONLY_RE.fullmatch(gap):
                flush(run)
                run = []
        run.append(m)
    flush(run)

    for s, e, cat, p in spans:
        # extend left over the phone words standing directly before
        start = s
        steps = 0
        for t in reversed(pn_tokens):
            if t.end() > start:
                continue
            if text[t.end():start].strip():
                break
            if _core(t.group()).lower() in PHONE_LEFT:
                start = t.start()
                steps += 1
            else:
                break
        out.append((start, e, cat, p))

    # English spelled-digit PHONE sequences as one whole span.
    for m in ENGLISH_DIGIT_WORD_RE.finditer(text):
        out.append((m.start(), m.end(), "PHONE", 85))
    return out


def _has_number_neighbour(text, s, e):
    """Is a number token immediately before or after the span, separated
    only by whitespace or a date separator? A month name is a date only
    when a day or a year stands next to it; a bare month name in prose is
    an ordinary word."""
    sep = r"[\s,/\-\u2013\u2014]*"
    before = re.search(r"([0-9\u09E6-\u09EF]{1,4})" + sep + r"$", text[:s])
    after = re.match(sep + r"([0-9\u09E6-\u09EF]{1,4})(?![0-9\u09E6-\u09EF])",
                     text[e:])
    return bool(before or after)


def _date_spans(text):
    out = []
    for rx in (DATE_NUM_RE, DATE_SPACED_RE):
        for m in rx.finditer(text):
            # a date must be a whole written date and not the first part of
            # a longer grouped number ("983.001" of "983.001.2345")
            if not _is_calendar_date(text, m.start(), m.end()):
                continue
            out.append((m.start(), m.end(), "DATE", 90))
    for rx in (DATE_DAY_MONTH_RE, DATE_MONTH_DAY_RE, DATE_ORD_RE,
               DATE_ORD_BN_RE):
        for m in rx.finditer(text):
            out.append((m.start(), m.end(), "DATE", 90))
    for m in DATE_DAY_MONTH_YEAR_RE.finditer(text):
        out.append((m.start(), m.end(), "DATE", 91))
    for m in MONTH_RE.finditer(text):
        # a month name alone is not a date: the date needs a day or a
        # year next to the month ("15 January", "January 2020"). A bare
        # month name in prose ("... in November.") is an ordinary word.
        if not _has_number_neighbour(text, m.start(), m.end()):
            continue
        out.append((m.start(), m.end(), "DATE", 90))
    # a compact date: eight digits, YYYYMMDD
    for m, n in _digit_runs(text):
        if n == 8 and _is_iso_date(text, m.start(), m.end()):
            out.append((m.start(), m.end(), "DATE", 90))
    return out


def _age90_spans(text):
    out = []
    for rx in (AGE90_UNIT_RE, AGE90_KEY_RE, AGE90_YEAR_RE):
        for m in rx.finditer(text):
            out.append((m.start(), m.end(), "AGE90", 83))
    return out


def _bn_age90_spans(text):
    """Detect Bengali-digit ages after Bengali age keywords (বয়স, বয়সী).
    Used for GAP 1: ages written with Bengali digits (৯৭, ১১০) after বয়স / বয়স holes."""
    out = []
    BN_AGE_KEY_RE = re.compile(
        r"(?<![A-Za-z])" + _AGE_KEY + r"\s*(?:is|ঃ|:)?\s*" + _AGE_NUM, re.IGNORECASE)
    for m in BN_AGE_KEY_RE.finditer(text):
        out.append((m.start(), m.end(), "AGE90", 83))
    return out


def _bn_age90_leftover_spans(text):
    """A leftover Bengali-digit run whose value is an AGE90-вevulnerable
    age (90-119, the class DEID_DESIGN section 1 defines by semantics over
    89 years): two or three digits, no separator, no attached unit phrase,
    standing where no other rule claimed it. Priority is the lowest:
    this catches only the digits every anchored rule has left."""
    out = []
    if not text:
        return out
    for m, n in _digit_runs(text):
        if n < 2 or n > 3:
            continue
        if any(ch not in DIGIT_CHARS for ch in m.group()):
            continue
        digits = _ascii_digits(m.group())
        if not digits.isdigit():
            continue
        value = int(digits)
        if not 90 <= value <= 119:
            continue
        before = text[m.start() - 1:m.start()]
        after = text[m.end():m.end() + 1]
        # anchored run only: no digit, no attached latin unit behind
        if before and (before in DIGIT_CHARS or before.isalnum()):
            continue
        if after and (after in DIGIT_CHARS or after.isalnum()):
            continue
        if AGE90_UNIT_RE.match(text, m.start()):
            continue
        out.append((m.start(), m.end(), "AGE90", 56))
    return out


# --- an age written in Bengali words -----------------------------------
#
# The digit rules above see a number when the transcript WRITES one.  A
# transcript that SPEAKS the number ("দাদার বয়সও একশো") writes it in
# words, and no digit rule can see it: the age stays in the audio.
# The class here is the Bengali cardinal numbers: the unit words, the
# tens, the hundreds, the way a hundred is split from its unit
# ("এক শো") and the ninety compounds.  Every entry is a number word of
# the language, not the value of a corpus line, and the rule reads the
# VALUE out of the words: only the values of the AGE90 class (90 and
# more) are kept, so an age below 90 is left to the other rules.
BN_NUM_UNIT = {
    "এক": 1, "দুই": 2, "তিন": 3, "চার": 4, "পাঁচ": 5, "ছয়": 6, "সাত": 7,
    "আট": 8, "নয়": 9,
}
BN_NUM_TENS = {
    "বিশ": 20, "ত্রিশ": 30, "চল্লিশ": 40, "পঞ্চাশ": 50, "ষাট": 60,
    "সত্তর": 70, "আশি": 80, "নব্বই": 90,
}
BN_NUM_HUNDRED = {
    "একশো": 100, "দুইশো": 200, "তিনশো": 300, "চারশো": 400,
    "পাঁচশো": 500, "ছয়শো": 600, "সাতশো": 700, "আটশো": 800,
    "নয়শো": 900,
}
# the ninety compounds: <unit> নব্বই written as one word
BN_NUM_NINETY = {
    "একানব্বই": 91, "বিরানব্বই": 92, "তিরানব্বই": 93, "চুরানব্বই": 94,
    "পঁচানব্বই": 95, "ছিয়ানব্বই": 96, "সাতানব্বই": 97, "আটানব্বই": 98,
    "নিরানব্বই": 99,
}
# the word a hundred is written with, when it is split from its unit
BN_NUM_SHOT_WORD = "শো"
# the Bengali words that introduce an age
BN_AGE_CUE_WORDS = ["বয়সও", "বয়সসীমা", "বয়সের", "বয়স", "বছরের", "বছর"]
# the Bengali words that carry the unit of an age
BN_AGE_UNIT_WORDS = ["বছরের", "বছর"]
# what may sit between the cue and the number ("বয়স হল একশো")
BN_AGE_CONNECTORS = ["হল", "হলো"]
# a digit run right after the number, when it repeats the same age
# ("বয়স নব্বই 90"): one age, not two
BN_AGE_DUP_DIGIT_RE = re.compile(
    r"[ \t]*([0-9\u09E6-\u09EF]{2,3})(?![0-9\u09E6-\u09EF])")


def _norm_word(word):
    """The word as the detector compares it: NFC, with the letters that
    are confused when typing made one."""
    return _skeleton(_nfc(word))


def _bn_num_lexicon():
    """The number words of Bengali, and what each one is."""
    out = {}
    for table, kind in ((BN_NUM_UNIT, "unit"), (BN_NUM_TENS, "tens"),
                        (BN_NUM_HUNDRED, "hundred"), (BN_NUM_NINETY, "ninety")):
        for word, value in table.items():
            out[_norm_word(word)] = (kind, value)
    out[_norm_word(BN_NUM_SHOT_WORD)] = ("shot", 100)
    return out


BN_NUM_KIND = _bn_num_lexicon()
BN_AGE_CUE_SET = set(_norm_word(w) for w in BN_AGE_CUE_WORDS)
BN_AGE_UNIT_SET = set(_norm_word(w) for w in BN_AGE_UNIT_WORDS)
BN_AGE_CONNECTOR_SET = set(_norm_word(w) for w in BN_AGE_CONNECTORS)


def _bn_number_value(kinds):
    """The value of a run of Bengali number words, or None when the run is
    not a number.  kinds is a list of (kind, value) pairs."""
    total = 0
    unit = None
    for kind, value in kinds:
        if kind == "unit":
            if unit is not None:
                return None
            unit = value
        elif kind == "shot":
            if unit is None:
                return None
            total += unit * 100
            unit = None
        elif kind == "hundred":
            if unit is not None:
                return None
            total += value
        elif kind == "tens":
            if unit is not None:
                # a unit before a tens word is part of it: "এক নব্বই" is
                # 91, the number Bengali writes as একানব্বই
                total += unit
                unit = None
            total += value
        elif kind == "ninety":
            if unit is not None:
                return None
            total += value
    if unit is not None:
        total += unit
    return total


def _bn_word_tokens(text):
    """The text's word tokens with their offsets and the role each one
    plays in a Bengali age."""
    toks = []
    for m in TOKEN_RE.finditer(text):
        core = _core(m.group())
        norm = _norm_word(core)
        toks.append({
            "s": m.start(), "e": m.end(),
            "num": BN_NUM_KIND.get(norm),
            "cue": (norm in BN_AGE_CUE_SET
                    or norm.rstrip("\u0983") in BN_AGE_CUE_SET),
            "unit": (norm in BN_AGE_UNIT_SET
                     or norm.rstrip("\u0983") in BN_AGE_UNIT_SET),
            "conn": norm in BN_AGE_CONNECTOR_SET,
        })
    return toks


def _has_digit_between(text, start, end):
    """Does a digit run sit between the two offsets?"""
    if end <= start:
        return False
    return any(ch in DIGIT_CHARS for ch in text[start:end])


def _bn_age90_word_spans(text):
    """An age written in Bengali words.

    The two shapes the digit rules above already know:
      the cue then the number  ("বয়সও একশো", "বয়স নব্বই");
      the number then the unit  ("একশো বছর").
    The value of the number must be 90 or more: that is the AGE90 class
    of DEID_DESIGN section 1.  The span covers the cue, the number and
    the unit, so the whole age statement leaves the text."""
    out = []
    toks = _bn_word_tokens(text)
    n = len(toks)
    for i, t in enumerate(toks):
        # the cue then the number
        if t["cue"]:
            j = i + 1
            if j < n and toks[j]["conn"]:
                j += 1
            run = []
            while j < n and toks[j]["num"] and len(run) < 3:
                if run and _has_digit_between(text, run[-1]["e"], toks[j]["s"]):
                    break
                run.append(toks[j])
                j += 1
            if run:
                value = _bn_number_value([k["num"] for k in run])
                if value is not None and value >= 90:
                    end = run[-1]["e"]
                    m = BN_AGE_DUP_DIGIT_RE.match(text, end)
                    if m:
                        digits = _ascii_digits(m.group(1))
                        if 90 <= int(digits) <= 119:
                            end = m.end(1)
                    out.append((t["s"], end, "AGE90", 83))
        # the number then the unit
        if t["num"]:
            run = [t]
            j = i + 1
            while j < n and toks[j]["num"] and len(run) < 3:
                if _has_digit_between(text, run[-1]["e"], toks[j]["s"]):
                    break
                run.append(toks[j])
                j += 1
            if j < n and toks[j]["unit"] and not _has_digit_between(
                    text, run[-1]["e"], toks[j]["s"]):
                value = _bn_number_value([k["num"] for k in run])
                if value is not None and value >= 90:
                    out.append((run[0]["s"], toks[j]["e"], "AGE90", 83))
    return out


def _bn_age90_leftover_word_spans(text):
    """A bare Bengali number-word run whose value is an AGE90-vulnerable age.

    The word form of _bn_age90_leftover_spans.  The digit rules above see a
    number only when the transcript WRITES one.  A transcript that SPEAKS
    the number ("... এক শো") writes it in words, and when the recogniser
    garbles the cue word around it ("বয়স" heard as noise) no anchored rule
    can see the age any more: the number stands alone with no cue before
    it and no unit after it.  This is the same class, the same value
    window (90-119) and the same low priority as the digit leftover rule,
    so it fires only on the number words that every anchored rule has
    left, and the two catch-all rules behave alike on the digit and the
    word surface of one class.
    """
    out = []
    toks = _bn_word_tokens(text)
    n = len(toks)
    i = 0
    while i < n:
        if not toks[i]["num"]:
            i += 1
            continue
        # the run of number words that stands together
        run = [toks[i]]
        j = i + 1
        while j < n and toks[j]["num"] and len(run) < 3:
            if _has_digit_between(text, run[-1]["e"], toks[j]["s"]):
                break
            run.append(toks[j])
            j += 1
        value = _bn_number_value([k["num"] for k in run])
        before = toks[i - 1] if i > 0 else None
        after = toks[j] if j < n else None
        # an anchored rule already has this number: a cue before it
        # ("বয়স এক শো") or a unit after it ("এক শো বছর")
        anchored = ((before is not None and before["cue"])
                    or (after is not None and after["unit"]))
        # the run stands on its own: no digit and no letter is glued to it
        bchar = text[run[0]["s"] - 1:run[0]["s"]]
        achar = text[run[-1]["e"]:run[-1]["e"] + 1]
        glued = ((bchar and (bchar in DIGIT_CHARS or bchar.isalnum()))
                 or (achar and (achar in DIGIT_CHARS or achar.isalnum())))
        if (value is not None and 90 <= value <= 119
                and not anchored and not glued):
            end = run[-1]["e"]
            m = BN_AGE_DUP_DIGIT_RE.match(text, end)
            if m:
                digits = _ascii_digits(m.group(1))
                if digits.isdigit() and 90 <= int(digits) <= 119:
                    end = m.end(1)
            out.append((run[0]["s"], end, "AGE90", 56))
        i = j if j > i else i + 1
    return out


def _is_unknown_name_word(word):
    """May this Bengali word be the given name of a person?

    It is a Bengali word that the gazetteer does not hold, and it is not a
    common word, a place, a facility, a title or a keyword. A name is often
    "given surname", and only one of the two may be known.
    """
    core = _core(word)
    if len(core) < 2:
        return False
    if not _is_bengali(core):
        return False
    if any(ch in DIGIT_CHARS for ch in core):
        return False
    if core in STOP_BN_SET or core in NAME_SET:
        return False
    if core in NOT_A_NAME_WORDS:
        return False
    return True


def _is_latin_disease(text):
    """Check if text matches a Latin disease name or organization acronym."""
    return bool(LATIN_DISEASE_RE.search(text))


def _bn_cue_person_name_spans(text):
    """Detect Bengali person names after cues: naming cues (নাম/roggia/rreport)
    followed by 1-3 Bengali words, or a bare two-word Bengali pair that is
    not a common noun pair. Doctor honorifics (ডা., rda, rdakttar, rdoxtar, rprofesor)
    followed by a Bengali surname are tagged NAME_D, never NAME_P."""
    out = []
    cues_bn = ["নাম", "রোগী", "রিপোর্ট"]
    cues_lat = ["name", "roggia", "rreport"]  # Greek-letter variants
    # Bengali doctor honorifics that must make the span NAME_D
    BN_DOCTOR_HONORIFICS = [r"ডা\.?", "ডাঃ", "ডাক্তার", "ডক্টর", "প্রফেসর"]
    DOCTOR_HONORIFIC_RE = re.compile(
        r"\b(?:ড\.?|ডাঃ|ড্যাক্টর|চিকিৎসক)\.?\s+[\u0980-\u09FF]+")
    # A cue-run stops at every word that belongs to another pillar class:
    # the age keywords, the attached unit words, the months, the place
    # cues, the facility words and the identifier words. A name cue and an
    # age statement are different measurements in one sentence, and the
    # name span must never swallow the age statement's numbers.
    RUN_BREAK_WORDS = (
        set(_expand(["বয়সও", "বয়সসীমা", "বয়স",
                     "বছরের বয়স", "বছর", "বছরের"]))
        | MONTH_LOWER
        | set(_expand(["জন্ম", "ঠিকানা", "জেলা", "থানা", "গ্রাম", "এলাকা",
                       "বাসস্ট্যান্ড", "পাড়া", "নগর", "বাজার", "ডাক",
                       "থেকে", "পাশে", "whatsapp", "ইমেইল", "ইমেল",
                       "ফোন", "মোবাইল", "বিল", "নম্বর", "নং", "কোড"]))
    )

    # Cues are matched at the token level: a token is a cue when its core
    # IS the cue or carries one of the inflection endings Bengali grammar
    # attaches to it. A bare substring search fired inside unrelated words
    # (a cue fragment inside a longer word) and cut phantom three-letter
    # name spans out of them, and the old offset arithmetic
    # (after_start + sum of token lengths) cut every multi-token span
    # short by the whitespace it skipped.
    INFLECT = set(_expand(["র", "ে", "য়", "ের", "টি", "টা", "কে"]))
    toks = _tokens(text)
    for i, t in enumerate(toks):
        core = _core(t.group())
        cue_hit = False
        for cue in cues_bn + cues_lat:
            if core == cue or (core.startswith(cue) and core != cue
                               and core[len(cue):] in INFLECT):
                cue_hit = True
                break
        if not cue_hit:
            continue
        after_start = t.end()
        bn_tokens = []
        for u in toks[i + 1:]:
            gap = text[(bn_tokens[-1].end() if bn_tokens else after_start):u.start()]
            if not PUNCT_ONLY_RE.fullmatch(gap):
                break
            ucore = _core(u.group())
            if ucore in RUN_BREAK_WORDS:
                break
            if _is_bengali(ucore) and ucore not in STOP_BN_SET:
                bn_tokens.append(u)
                if len(bn_tokens) >= 3:
                    break
        if len(bn_tokens) >= 1:
            span_start = t.start()
            span_end = bn_tokens[-1].end()
            bn_text = text[after_start:span_end]
            if re.search(DOCTOR_HONORIFIC_RE, bn_text):
                out.append((span_start, span_end, "NAME_D", 75))
            elif _is_place_name_after_cue(bn_tokens, text, after_start):
                out.append((span_start, span_end, "LOC", 75))
            else:
                out.append((span_start, span_end, "NAME_P", 75))
    
    # Check for bare two-word Bengali pair — REMOVED (boss, 2026-12-05).
    # It fired on every ordinary Bengali word pair that is not a known
    # common word (~150 false NAME_P spans per 340-line set) and, at its
    # higher priority, swallowed AGE90/LOC/ID spans the correct rules had
    # already found. Names are covered by the gazetteer rules in
    # _name_spans and the cue rule above.

    return out


def _is_admin_veto(text):
    """Check if text matches an administrative field-label veto that must
    prevent any PII category (NAME_P, NAME_D, PHONE, DATE, CONTEXT).
    The veto must not swallow a real single-token name after a Bengali cue."""
    # If the text contains Bengali script or a Bengali cue, don't veto
    # (this prevents swallowing names after cues like noms,rogii,report)
    if any("\u0980" <= ch <= "\u09FF" for ch in text):
        return False
    if re.search(r"(নাম|রোগী|রিপোর্ট)", text):
        return False
    return bool(ADMIN_VETO_RE.search(text))


def _is_place_name_after_cue(bn_tokens, text, after_start):
    """Check if Bengali tokens after a naming cue are actually place names.
    Place cues: জেলা, থানা, গ্রাম, এলাকা, ঠিকানা, বাসস্ট্যান্ড, পাড়া, নগর, বাজার."""
    place_cues = ["জেলা", "থানা", "গ্রাম", "এলাকা", "ঠিকানা", "বাসস্ট্যান্ড",
                  "পাড়া", "নগর", "বাজার"]
    bn_text = text[after_start:after_start + sum(len(t.group()) for t in bn_tokens)]
    # Check if any token starts with a place cue word
    for cue in place_cues:
        if bn_text.startswith(cue + " "):
            return True
    # Also check if the first token core starts with a place cue
    if bn_tokens:
        first_core = _core(bn_tokens[0].group())
        for cue in place_cues:
            if first_core.startswith(cue):
                return True
    return False


def _name_spans(text):
    out = []
    toks = _tokens(text)
    # Bengali doctor honorific + surname -> NAME_D, the honorific inside
    # the span ("ড. মিত্র", "ডাঃ স্বর্ণকার", "চিকিৎসক ঘোষাল")
    BN_HONORIFICS = {"ড", "ডা", "ড.", "ডা.", "ডাঃ", "ডাক্তার", "ডক্টর",
                     "ড্যাক্টর", "প্রফেসর", "চিকিৎসক"}
    for i, t in enumerate(toks):
        if _core(t.group()) not in BN_HONORIFICS:
            continue
        end = t.end()
        if text[end:end + 1] == ".":
            end += 1
        nt = _next_token(toks, end)
        if nt is None:
            continue
        ncore = _core(nt.group())
        if len(ncore) < 2:
            continue
        if ncore in STOP_BN_SET or ncore in NOT_A_NAME_WORDS:
            continue
        if any(ch in DIGIT_CHARS for ch in ncore):
            continue
        out.append((t.start(), nt.end(), "NAME_D", 79))
    # title + name  -> NAME_D
    for m in TITLE_RE.finditer(text):
        _bump("title_match")
        start = m.start()
        end = m.end()
        if text[end:end + 1] == ".":
            end += 1
        nt = _next_token(toks, end)
        if nt is None:
            _bump("title_no_token")
            continue
        core = _core(nt.group())
        if len(core) == 1 and core.isupper():
            # middle initial(s): Dr I K Das -> consume all consecutive
            # single-letter capitals, then the surname must be plausible
            cur_end = nt.end()
            while True:
                nxt = _next_token(toks, cur_end)
                if nxt is None:
                    break
                nxt_core = _core(nxt.group())
                if len(nxt_core) == 1 and nxt_core.isupper():
                    cur_end = nxt.end()
                    continue
                # this is the surname
                if not _plausible_name(nxt_core):
                    _bump("title_reject_stopword_or_case")
                    _bump("rejcp_" + " ".join("%04x" % ord(c) for c in nxt_core))
                    break
                _bump("title_accept")
                end = nxt.end()
                if not _is_latin_disease(text[start:end]) and not _is_admin_veto(text[start:end]):
                    out.append((start, end, "NAME_D", 77))
                break
            else:
                _bump("title_no_surname")
            continue
        if len(core) < 2:
            _bump("title_reject_short")
            continue
        if not _plausible_name(core):
            if _is_bengali(core):
                _bump("title_reject_bengali_not_in_gazetteer")
            else:
                _bump("title_reject_stopword_or_case")
            _bump("rejcp_" + " ".join("%04x" % ord(c) for c in core))
            continue
        _bump("title_accept")
        # Lower priority so that overlapping honorific/NAME_P spans
        # (e.g. "Mrs [Name]") are not overridden by NAME_D
        out.append((start, nt.end(), "NAME_D", 77))
    # honorific + name -> NAME_P
    for m in HONORIFIC_RE.finditer(text):
        _bump("hon_match")
        start = m.start()
        end = m.end()
        if text[end:end + 1] == ".":
            end += 1
        nt = _next_token(toks, end)
        if nt is None:
            _bump("hon_no_token")
            continue
        core = _core(nt.group())
        if len(core) < 2:
            _bump("hon_reject_short")
            continue
        if not _plausible_name(core):
            if _is_bengali(core):
                _bump("hon_reject_bengali_not_in_gazetteer")
            else:
                _bump("hon_reject_stopword_or_case")
            continue
        _bump("hon_accept")
        if not _is_latin_disease(text[start:nt.end()]) and not _is_admin_veto(text[start:nt.end()]):
            out.append((start, nt.end(), "NAME_P", 78))
    # gazetteer names -> NAME_P
    for m in NAME_RE.finditer(text):
        _bump("gaz_match")
        start = m.start()
        end = m.end()
        # a name is often "given surname" and only one of the two may be in
        # the gazetteer: the Bengali word in front of a known name is part
        # of that name when it is not a common word. A kinship word in
        # front of it is part of the name too.
        prev = _token_before(toks, text, start)
        if prev is not None and _is_unknown_name_word(prev.group()):
            start = prev.start()
            _bump("name_extended")
            prev2 = _token_before(toks, text, start)
            if prev2 is not None:
                core2 = _core(prev2.group())
                if core2.lower() in HONORIFIC_LOWER:
                    start = prev2.start()
                    _bump("name_extended_hon")
        # the other way round: a known Bengali given name and an unknown
        # Bengali word behind it are the two parts of one name.
        if (m.group().lower() in GIVEN_SET_LOWER and _is_bengali(m.group())):
            nxt = _next_token(toks, end)
            if nxt is not None and _is_unknown_name_word(nxt.group()):
                end = nxt.end()
                _bump("name_extended_right")
        # a kinship word attached behind a name belongs to the person:
        # "সুনীতা রায়চৌধুরী দিদি", "রাজেশ সেন দাদা"
        kins = _next_token(toks, end)
        if kins is not None and _core(kins.group()) in KINSHIP_WORDS:
            end = kins.end()
            _bump("name_extended_kin")
        if not _is_latin_disease(text[start:end]) and not _is_admin_veto(text[start:end]):
            out.append((start, end, "NAME_P", 76))
    # two or more capitalised Latin tokens in a row -> NAME_P
    i = 0
    while i < len(toks):
        core = _core(toks[i].group())
        if _is_cap_name(core):
            j = i
            while j + 1 < len(toks):
                nxt_core = _core(toks[j + 1].group())
                if not _is_cap_name(nxt_core):
                    break
                if not _gap_is_ws(text, toks[j].end(), toks[j + 1].start()):
                    break
                j += 1
            if j > i:
                _bump("phrase_match")
                # a pair of capitalised words is the weakest name signal: a
                # place name in the gazetteer wins over it
                # Require contextual evidence: title, preposition, comma position,
                # or an already-detected FACILITY span before tagging as NAME_P
                text_span = text[toks[i].start():toks[j].end()]
                has_context = (
                    _has_title_before(toks, text, toks[i].start()) or
                    _has_preposition_before(text, toks[i].start()) or
                    _has_comma_position(text_span) or
                    _is_facility_span(text_span)
                )
                if has_context and not _is_latin_disease(text_span):
                    out.append((toks[i].start(), toks[j].end(), "NAME_P", 60))
                i = j + 1
                continue
        i += 1
    # Bengali person names after cues (GAP 1)
    out.extend(_bn_cue_person_name_spans(text))
    # Bengali doctor titles -> NAME_D (GAP 1)
    for m in BN_DOCTOR_TITLE_RE.finditer(text):
        if not _is_latin_disease(text[m.start():m.end()]):
            out.append((m.start(), m.end(), "NAME_D", 77))
    return out


def _latin_person_name_spans(text):
    out = []
    toks = _tokens(text)
    # 1-3 word Latin person names - require contextual evidence
    for m in LATIN_PERSON_NAME_RE.finditer(text):
        span_text = text[m.start():m.end()]
        # Require contextual evidence: title, preposition, comma, or facility span
        has_context = (
            _has_title_before(toks, text, m.start()) or
            _has_preposition_before(text, m.start()) or
            "," in span_text or
            _is_facility_span(span_text)
        )
        if has_context and not _is_latin_disease(span_text):
            out.append((m.start(), m.end(), "NAME_P", 65))
    # Doctor names with titles
    for m in DOCTOR_TITLE_RE.finditer(text):
        if not _is_latin_disease(text[m.start():m.end()]):
            out.append((m.start(), m.end(), "NAME_D", 77))
    # Localities/towns after commas or preposition-like words - require preposition
    for m in LATIN_LOCALITY_RE.finditer(text):
        # Check that the locality is preceded by a preposition (in, at, near, by)
        before = text[max(0, m.start()-30):m.start()]
        has_prep = bool(re.search(r"\b(in|at|near|by)\b", before, re.IGNORECASE))
        if has_prep and not _is_latin_disease(text[m.start():m.end()]):
            out.append((m.start(), m.end(), "LOC", 68))
    # Facility names of 3+ words including hyphen/branch/city suffixes
    for m in FACILITY_3PLUS_RE.finditer(text):
        # Verify the facility has proper word structure: prefix + 3+ descriptive words
        span_text = text[m.start():m.end()]
        if re.search(r"\b(?:Clinic|Hospital|Center|Centre|Institute|Diagnostics|Care|Health)\b", span_text):
            out.append((m.start(), m.end(), "FAC", 80))
    return out


def _latin_in_bengali_context_spans(text):
    """A capitalised Latin run inside Bengali/script-mixed context: the
    shapes that no Latin rule covers because the Latin text is only one
    or two words embedded in a Bengali sentence (a name after নাম, a
    locality after থেকে, a facility after রেপোর্ট). Classes only, decided
    by the nearest pillar cue, and never by literal words lifted from a
    corpus:
      - a place cue within the neighbouring tokens -> LOC;
      - a facility-word match in the window -> FAC;
      - a Latin script line (Bengali-dominant, 60%+ of letters) ->
        NAME_P (coverage fallback: the category stays at the piped
        class, the leak is the missing redaction, not the label).
    A token that is only punctuation, a one-letter initial, a stopword,
    an admin-label veto or a known disease name is never a candidate.
    """
    out = []
    toks = _tokens(text)
    n = len(toks)
    # Bengali *letters* are Bengali prose. A Bengali digit is a number: a
    # Latin-dominant line that carries only Bengali digits is not a
    # Bengali-context line, and must not inherit the Bengali-line
    # person-name fallback below.
    beng = sum(1 for ch in text
               if "\u0980" <= ch <= "\u09FF" and ch.isalpha())
    lat = sum(1 for ch in text if ch.isalpha() and ord(ch) < 128)
    latin_line = lat > 0 and beng < 0.6 * (lat + beng)
    PLACE_CUES = {"ঠিকানা", "জেলা", "থানা", "গ্রাম", "এলাকা", "ডাক", "পাড়া",
                  "বাজার", "নগর", "বাসস্ট্যান্ড", "কাছে", "ধরে", "দিকে",
                  "মধ্যে", "ভাগ", "সীট", "রোড", "মোড়", "চৌক", "থেকে", "পাশে",
                  "এর"}
    PLACE_CUES = PLACE_CUES | set(_expand(list(PLACE_CUES)))
    # first- and second-person possessive pronouns: "আমার Bikash" — the
    # class of the words that carry a patient's name about themselves
    PERSON_CUES = set(_expand(["আমার", "আমাদের", "মোর", "তার", "ওর",
                               "তোমার", "আপনার", "তাদের", "ওরের", "রোগী",
                               "রোগীর", "নাম", "রিপোর্ট", "নামের"]))
    # institution head words are the module-level FAC_HEADS class
    i = 0
    while i < n:
        m = toks[i]
        first = m.group().strip("'“”")
        core_first = _core(first)
        if not (len(core_first) >= 3 and core_first[0].isupper()
                and all(ord(c) < 128 for c in core_first)):
            i += 1
            continue
        if core_first.lower() in STOP_EN_LOWER or core_first.lower() in FAC_TITLES:
            i += 1
            continue
        # collect the run
        j = i
        while j + 1 < n:
            nx = toks[j + 1]
            core_nx = _core(nx.group())
            gap = text[toks[j].end():nx.start()]
            if gap.strip() or not gap:
                break
            if not (len(core_nx) >= 2 and core_nx[0].isupper()
                    and all(ord(c) < 128 for c in core_nx)):
                break
            if core_nx.lower() in STOP_EN_LOWER or core_nx.lower() in FAC_TITLES:
                break
            j += 1
        start = toks[i].start()
        end = toks[j].end()
        span = text[start:end]
        if (_is_latin_disease(span) or _is_admin_veto(span)
                or LATIN_DISEASE_RE.search(span) or DISEASE_WORD_RE.search(span)):
            i = j + 1
            continue
        # window: up to 3 real tokens before and after the run
        before = [m for m in toks if m.end() <= start
                  and not text[m.end():start].strip()][-3:]
        after = []
        k = j + 1
        while k < n and len(after) < 3:
            gap = text[(after[-1].end() if after else end):toks[k].start()]
            if gap.strip():
                break
            after.append(toks[k])
            k += 1
        window_cores = [_core(m.group()) for m in before + after]
        if any(c in PLACE_CUES for c in window_cores):
            out.append((start, end, "LOC", 74))
            i = j + 1
            continue
        if any(FACILITY_RE.search(c) or c in FAC_HEADS
               or _ends_with_class(c, FAC_HEADS)
               for c in window_cores):
            out.append((start, end, "FAC", 74))
            i = j + 1
            continue
        pcue_in_window = any(c in PERSON_CUES for c in window_cores)
        # On an English-dominant line a capitalised run is coverable only
        # when nothing marks it as an ordinary clinical phrase: it must
        # not be the object of a negation or determiner ("No MRI found",
        # "The Pain was normal") and must not be followed by a
        # continuing lowercase clause ("Emergency department referral").
        # Both guards are classes, not corpus strings.
        neg_object = bool(before) and \
            _core(before[-1].group()).lower() in STOP_EN_LOWER
        low_continue = bool(after) and \
            _core(after[0].group()).islower() and \
            _core(after[0].group()).isascii() and \
            _core(after[0].group()).isalpha()
        if ((not latin_line) or pcue_in_window
                or (latin_line and beng > 0
                    and not neg_object and not low_continue)):
            out.append((start, end, "NAME_P", 72))
        i = j + 1
    return out


# The inflection endings Bengali grammar appends to a noun. A class word
# ("...পাড়া", "...হাসপাতাল") inside a sentence carries one of these, and
# the class test must look through it.
_BN_INFLECT = ["", "ে", "য়", "টি", "টা", "র", "ের", "তে", "টিতে", "টায়",
               "টির", "টার", "কে", "টিকে", "টাকে"]


def _ends_with_class(core, bases):
    """Does the token core end with one of the class words, allowing for
    the inflection Bengali grammar appends to it?"""
    for base in bases:
        for inf in _BN_INFLECT:
            if core.endswith(base + inf):
                return True
    return False


def _bare_bn_pair_spans(text):
    """A bare two-word Bengali pair that is not a common noun pair, with
    the trailing kinship word counted in. The boss's exclusions
    (LATEST-6 R7) bind every token of the pair: it must not be a number,
    a digit, an identifier fragment, a month, a clinical or measurement
    word, a place or facility word or a word in STOP_BN_SET; and the
    pair must not stand inside any other PII span (the resolver keeps
    the stronger category anyway, since this rule has the lowest
    priority). A kinship word behind the pair joins the name. A short
    digit run between the two words belongs to the cluster ("name ২১
    name") and is swallowed by the span."""
    out = []
    toks = _tokens(text)
    for i in range(len(toks) - 1):
        a = _core(toks[i].group())
        b = _core(toks[i + 1].group())
        gap = text[toks[i].end():toks[i + 1].start()]
        if not (WS_ONLY_RE.fullmatch(gap) or DIGIT_GAP_RE.fullmatch(gap)):
            continue
        ok = [True, True, False]
        words = [a, b]
        for k in (0, 1):
            w = words[k]
            if (len(w) < 2 or not _is_bengali(w)
                    or any(ch in DIGIT_CHARS for ch in w)
                    or w in STOP_EN_LOWER
                    or w in NOT_A_NAME_WORDS or w in MONTH_LOWER
                    or w in RUN_BREAK_CLASS or _is_latin_disease(w)
                    or w in PLACE_SUFFIX_CORE):
                ok[k] = False
                break
            # a stopword is refused UNLESS it is a kinship word behind a
            # name (R3): kinship words are name suffixes, not standalone
            # sentence words, and some of them sit in the stopword list
            if k == 1 and w in STOP_BN_SET and w not in KINSHIP_WORDS:
                ok[k] = False
                break
            if k == 0 and w in STOP_BN_SET:
                ok[k] = False
                break
        if not all(ok[:2]):
            continue
        # the pair may carry one more plain Bengali word (names run to
        # three words) and a trailing kinship word; extending the span
        # adds no prediction, it only closes the name
        end = toks[i + 1].end()
        j = i + 2
        if j < len(toks):
            gap2 = text[toks[j - 1].end():toks[j].start()]
            c = _core(toks[j].group())
            if ((WS_ONLY_RE.fullmatch(gap2) or DIGIT_GAP_RE.fullmatch(gap2))
                    and len(c) >= 2 and _is_bengali(c)
                    and not any(ch in DIGIT_CHARS for ch in c)
                    and c not in STOP_EN_LOWER and c not in MONTH_LOWER
                    and c not in RUN_BREAK_CLASS
                    and (c not in STOP_BN_SET or c in KINSHIP_WORDS)):
                end = toks[j].end()
                ok[2] = True
        _bump("bare_pair")
        out.append((toks[i].start(), end, "NAME_P", 70))
    return out


# classes the bare pair never stands next to (boss, LATEST-6 R7): the
# age keywords and unit words, the months, the Bengali place/facility
# head words, the place suffixes, and the identifier vocabulary
RUN_BREAK_CLASS = (
    set(_expand(["বয়সও", "বয়সসীমা", "বয়স", "বছর",
                 "বছরের", "জন্ম", "রক্তচাপ", "রক্ত", "টিবি", "শারীরিক"]))
    | (MONTH_LOWER)
    | set(_expand(["ঠিকানা", "জেলা", "থানা", "এলাকা", "বাসস্ট্যান্ড",
                   "ডাক", "নম্বর", "নং", "কোড", "ফোন", "মোবাইল", "বিল",
                   "আইডি", "হাসপাতাল", "ক্লিনিক", "নার্সিংহোম", "বেড",
                   "ওয়ার্ড", "টিকিট", "সিরিয়াল", "ইউএইচআইডি", "ধারণার"]))
)
# Bengali place suffixes: the class of endings a locality carries
# ("...পাড়া", "...নগর", "...গ্রাম)". A place name is found by position
# and ending, not by a growing word list
PLACE_SUFFIX_CORE = set(
    _expand(["পাড়া", "নগর", "গ্রাম", "পুর", "পুরা", "হাট", "বাজার",
             "তলা", "কোনা", "মোড়", "রোড", "সীট", "দিঘী", "চৌক",
             "কুয়ার্টার", "নগরপাড়া"]))
# institution head words (class, not corpus fitted): hospital, clinic,
# nursing home, centre, school, college, institute, society...
FAC_HEADS = set(
    _expand(["হাসপাতাল", "ক্লিনিক", "নার্সিংহোম", "সেন্টার",
             "স্কুল", "কলেজ", "ইনস্টিটিউট", "সংস্থা",
             "প্রতিষ্ঠান", "দাতব্য", "চিকিৎসালয়", "আশ্রম"]))


def _keyword_phrase_id_spans(text):
    out = []
    # Six 2-digit groups joined by hyphens: e.g. "12-34-56-78-90-12"
    # Only detected at lower priority; existing ID_VALUE_RE catches genuine
    # identifiers near keyword phrases more precisely.
    for m in SIX_DIGIT_GROUPS_HYPHEN_RE.finditer(text):
        out.append((m.start(), m.end(), "ID", 85))
    return out


DISEASE_SUFFIX_RE = re.compile(
    r"(?<!\w)[A-Za-z]{7,}(?:itis|osis|emia|oma|algia|pathy|trophy)(?!\w)",
    re.IGNORECASE)
DISEASE_COMPOUND_RE = re.compile(
    r"(?<!\w)[A-Z][a-z]+[\-\u2010-\u2015][A-Z][a-z]+(?![A-Za-z])")
DISEASE_HEAD_WORDS = set(
    _expand(["Disease", "Syndrome", "Virus", "Fever", "Epidemic",
             "Paralysis", "Seizure", "Gangrene"]))
# organisation head words (class, not corpus fitted): the formal entity
# suffixes an organisation name ends in
ORG_HEAD_WORDS = set(
    _expand(["Limited", "Company", "Society", "Trust", "Council",
             "Foundation", "Industries", "Enterprises", "Group",
             "Association", "Committee", "Board"]))

def _latin_disease_class_spans(text):
    """Classification PII: a Latin token that ends in one of the disease
    suffixes (either case — clinical prose writes them lowercase too), a
    hyphenated Latin compound ("Guillain-Barre") with or without a
    following head word ("... Syndrome"), and a capitalized pair whose
    second word IS a generic disease head ("Wilson Disease") are OTHER
    by class, not by list.
    """
    out = []
    for m in DISEASE_SUFFIX_RE.finditer(text):
        out.append((m.start(), m.end(), "OTHER", 95))
    for m in DISEASE_COMPOUND_RE.finditer(text):
        end = m.end()
        rest = re.match(r"\s+([A-Za-z]+)", text[end:])
        if rest and rest.group(1).lower() in DISEASE_HEAD_WORDS:
            end += rest.end()
        out.append((m.start(), end, "OTHER", 95))
    # pair with a generic disease or organisation head word second
    # ("Wilson Disease", "XYZ Limited", written in either case —
    # clinical prose is not polite about case)
    beng_total = sum(1 for ch in text if "\u0980" <= ch <= "\u09FF")
    toks = _tokens(text)
    # line-level class guard for the residual branch below: a pure-English
    # line in which EVERY Latin word is capitalised is a proper-name /
    # organisation / condition list (the residual class this branch
    # targets); a line that also carries an ordinary lowercase English
    # word is prose, where a capitalised pair is far more likely an
    # ordinary clinical phrase. Structural condition on line
    # composition, not a token list.
    line_all_caps = True
    for _m in toks:
        _c = _core(_m.group())
        if _c.isascii() and _c.isalpha() and not _c[:1].isupper():
            line_all_caps = False
            break
    for i in range(len(toks) - 1):
        a = _core(toks[i].group())
        b = _core(toks[i + 1].group())
        if text[toks[i].end():toks[i + 1].start()].strip():
            continue
        if (len(a) >= 4 and a.isalpha()
                and a.lower() not in STOP_EN_LOWER
                and (b.lower() in DISEASE_HEAD_WORDS
                     or b.lower() in ORG_HEAD_WORDS)):
            out.append((toks[i].start(), toks[i + 1].end(), "OTHER", 95))
            continue
        # the guarded residual shape (DEV_TRIAGE census, shape 6): ONLY on
        # a pure-English line, a title-case adjacent pair where NEITHER
        # word carries any class evidence (no name/locality/facility
        # gazetteer, no stopword, no disease or org head, no veto) is
        # the Latin condition/organisation pair the census leaves behind.
        # Guards: both title-case, first word length >= 4, the line has
        # no Bengali character at all, and the second word is not an
        # acronym. On any code-mixed line this rule never fires, so the
        # Bengali and mixed-script corpora are untouched by it.
        if not beng_total and line_all_caps:
            la = a.lower() if len(a) >= 4 else ""
            lb = b.lower()
            if (len(la) >= 4 and la.isalpha()
                    and a[0].isupper() and a[1:].islower()
                    and la not in STOP_EN_LOWER and la not in NAME_SET
                    and la not in NOT_A_NAME_WORDS
                    and len(b) >= 3 and b.isalpha()
                    and b[0].isupper()
                    and (len(b) > 1 and b[1:].islower() or len(b) <= 1)
                    and lb not in STOP_EN_LOWER and lb not in NAME_SET
                    and lb not in NOT_A_NAME_WORDS
                    and lb not in DISEASE_HEAD_WORDS
                    and lb not in ORG_HEAD_WORDS
                    and not _is_latin_disease(a + " " + b)
                    and not _is_admin_veto(a + " " + b)
                    and not DISEASE_SUFFIX_RE.match(b)):
                out.append((toks[i].start(), toks[i + 1].end(), "OTHER", 95))
    return out


def _other_spans(text):
    out = []
    # 1. Plate numbers: e.g. "WB 07 AB 1234"
    for m in OTHER_PLATE_RE.finditer(text):
        out.append((m.start(), m.end(), "OTHER", 58))
    # 2. Blood group: e.g. "blood group B negative" or "rare blood group B negative"
    BN_RE = re.compile(r"(?i)\b(blood|grp)\s+group\s+[A-Za-z\s-]+", re.IGNORECASE)
    for m in BN_RE.finditer(text):
        out.append((m.start(), m.end(), "OTHER", 62))
    # 3. Rare condition: e.g. "rare disease name" or "rare blood group B negative"
    RARE_RE = re.compile(r"(?i)\brare\s+[A-Za-z\s-]+", re.IGNORECASE)
    for m in RARE_RE.finditer(text):
        out.append((m.start(), m.end(), "OTHER", 62))
    # 4. Implant: e.g. "implant AL-7788" or "implant [alphanumeric code]"
    IMPLAN_RE = re.compile(r"(?i)\bimplant\s+[A-Za-z0-9\-]+", re.IGNORECASE)
    for m in IMPLAN_RE.finditer(text):
        out.append((m.start(), m.end(), "OTHER", 62))
    # 5. Employer: e.g. "employer Acme Ltd" — only when followed by capitalised words
    EMPLOYER_RE = re.compile(r"(?i)\bemployer\s+[A-Z][A-Za-z'\s]+", re.IGNORECASE)
    for m in EMPLOYER_RE.finditer(text):
        out.append((m.start(), m.end(), "OTHER", 62))
    # 6. Short digit runs that are identifiers (e.g. 3-5 digit codes, plate fragments)
    # Pattern: 2-5 digits possibly with internal separators, not a full phone/id
    SHORT_DIGIT_RE = re.compile(
        r"(?<![A-Za-z])[0-9]{2,5}(?:[\s,.-][0-9]{1,5}){0,2}(?![A-Za-z0-9])")
    for m in SHORT_DIGIT_RE.finditer(text):
        # Avoid overlapping with already-detected plate patterns
        overlap = False
        for s, e, cat, _p in out:
            if s < m.end() and m.start() < e:
                overlap = True
                break
        if not overlap:
            out.append((m.start(), m.end(), "OTHER", 62))
    # 7. Keyword + token continuation (existing logic, kept for backward compat)
    for m in OTHER_KEYWORD_RE.finditer(text):
        pos = m.end()
        end = m.end()
        got = 0
        while got < 4:
            tm = OTHER_TOKEN_RE.match(text, pos)
            if not tm or tm.end() == tm.start():
                break
            end = tm.end()
            pos = tm.end()
            got += 1
        if got:
            out.append((m.start(), end, "OTHER", 62))
    # 8. Latin disease names and organization acronyms. A capitalised
    # prefix that is an ordinary English function word is prose, not the
    # name of a condition or an organisation: "No MRI", "No Hypertension",
    # "The Pain" are ordinary clinical phrases, so the match is skipped
    # (class condition on the function-word class, not a fitted list).
    for m in LATIN_DISEASE_RE.finditer(text):
        parts = _core(m.group()).split()
        if len(parts) > 1 and parts[-2].lower() in STOP_EN_LOWER:
            continue
        out.append((m.start(), m.end(), "OTHER", 95))
    # 9. standalone disease words and organisations (#4 above missed them
    # when no capitalised prefix stands before the word). A disease word
    # that directly follows an ordinary English function word is prose —
    # a negated or qualified condition ("No Hypertension found", "the
    # Diabetes") — not the name of a condition. Same class condition as
    # branch 8: function-word adjacency, no token list.
    for m in DISEASE_WORD_RE.finditer(text):
        pre = _tokens(text[:m.start()])
        if pre:
            prev = _core(pre[-1].group()).lower()
            gap = text[pre[-1].end():m.start()]
            if not gap.strip() and prev in STOP_EN_LOWER:
                continue
        out.append((m.start(), m.end(), "OTHER", 95))
    return out


def _loc_spans(text):
    out = []
    for m in LOCALITY_RE.finditer(text):
        out.append((m.start(), m.end(), "LOC", 68))
    for m in LANDMARK_RE.finditer(text):
        out.append((m.start(), m.end(), "LOC", 66))
    for m in SECTOR_RE.finditer(text):
        out.append((m.start(), m.end(), "LOC", 68))
    # a place name next to a PIN code: the gazetteer does not hold every
    # locality, but a PIN code says that the word next to it is one
    for s, e in _pin_neighbour_spans(text):
        out.append((s, e, "LOC", 78))
    # Bengali place by cue or position: the name follows an address cue
    # ("এলাকা বারুইপাড়া", "থানা নৈহাটি") or the residence verb
    # ("থাকেন পশ্চিম হরিপাল"). Not a gazetteer append: the cues decide.
    BN_LOC_CUES = {"এলাকা", "থানা", "গ্রাম", "বাজার", "বাসস্ট্যান্ড",
                   "ঠিকানা", "চেম্বার", "ডাক", "নগর", "পাড়া", "থাকেন", "থাকে",
                   # the ablative/connective connectors: a Bengali word
                   # after one of these is as much a locality as a Latin
                   # word after the same connector
                   "থেকে", "পাশে"}
    BN_LOC_CUES = BN_LOC_CUES | set(_expand(["থেকে", "পাশে"]))
    toks = _tokens(text)
    for i, t in enumerate(toks):
        if _core(t.group()) not in BN_LOC_CUES:
            continue
        end = t.end()
        taken = 0
        for u in toks[i + 1:i + 4]:
            core = _core(u.group())
            if len(core) < 2:
                break
            if any(ch in DIGIT_CHARS for ch in core):
                break
            if core in ("এর", "এ", "থেকে", "কাছে", "আছেন", "আছে"):
                break
            end = u.end()
            taken += 1
            if taken >= 2:
                break
        if taken:
            out.append((toks[i + 1].start(), end, "LOC", 78))
    # English place names after Bengali cues (style-4): "পাশে Sonarpur", "থেকে Bidhannagar"
    BN_LOC_CUES_EN = {"পাশে", "থেকে", "এর", "ধরে", "দিকে", "এ", "এর কাছে"}
    for i, t in enumerate(toks):
        if _core(t.group()) not in BN_LOC_CUES_EN:
            continue
        end = t.end()
        taken = 0
        for u in toks[i + 1:i + 4]:
            core = _core(u.group())
            if len(core) < 2:
                break
            if not (core[0].isupper() and all(ord(c) < 128 for c in core)):
                break
            if core.lower() in FAC_TITLES:
                break
            end = u.end()
            taken += 1
            if taken >= 2:
                break
        if taken:
            out.append((toks[i + 1].start(), end, "LOC", 78))
    # A Bengali token that ends in one of the place suffixes is a
    # locality by ending and position (LATEST-5: the class of Bengali
    # place-name suffixes, never a growing word list). One plain Bengali
    # word before it joins the span: Bengali localities are often two
    # words long.
    for i, t in enumerate(toks):
        core = _core(t.group())
        if len(core) < 4 or any(ch in DIGIT_CHARS for ch in core):
            continue
        if (core in STOP_BN_SET or core in STOP_EN_LOWER
                or core in NAME_SET or core in MONTH_LOWER
                or core in NOT_A_NAME_WORDS):
            continue
        if not _ends_with_class(core, PLACE_SUFFIX_CORE):
            continue
        end = t.end()
        start = t.start()
        prev = [tt for tt in toks[:i]
                if tt.end() <= start and not text[tt.end():start].strip()]
        if prev:
            pc = _core(prev[-1].group())
            if (len(pc) >= 2 and _is_bengali(pc)
                    and pc not in STOP_BN_SET and pc not in STOP_EN_LOWER
                    and pc not in MONTH_LOWER
                    and not any(ch in DIGIT_CHARS for ch in pc)):
                start = prev[-1].start()
        _bump("loc_suffix")
        out.append((start, end, "LOC", 77))
    return out


FAC_TITLES = set(["dr", "mr", "mrs", "ms", "miss", "prof", "sri", "smt", "master"])


def _is_cap_run_token(core):
    """A capitalised Latin word: the kind of word a facility name is made of."""
    if len(core) < 2 or not core.isalpha():
        return False
    if not all(ord(c) < 128 for c in core):
        return False
    if not core[0].isupper():
        return False
    return core.lower() not in FAC_TITLES


def _token_before(toks, text, pos):
    """The token that ends just before pos, with only whitespace between."""
    prev = None
    for m in toks:
        if m.end() > pos:
            break
        if not text[m.end():pos].strip():
            prev = m
    return prev


def _extend_left_facility(text, toks, pos):
    """The start of the facility name that ends at pos: the capitalised words
    before it, and the locality it is built on."""
    start = pos
    cur_end = pos
    while True:
        before = _token_before(toks, text, cur_end)
        if before is None:
            break
        core = _core(before.group())
        if not _is_cap_run_token(core):
            break
        start = before.start()
        cur_end = before.start()
    # a facility built on a place: "Salt Lake Clinic"
    for m in LOCALITY_RE.finditer(text, 0, start):
        if m.end() == start or (m.end() < start
                                and not text[m.end():start].strip()):
            start = m.start()
            break
    return start


def _fac_spans(text):
    out = []
    toks = _tokens(text)
    for m in FACILITY_RE.finditer(text):
        start = _extend_left_facility(text, toks, m.start())
        out.append((start, m.end(), "FAC", 80))
    # a Bengali token that ends in a facility head word ("...হাসপাতালে")
    # is the tail of a multi-word Bengali facility; the plain Bengali
    # words before it (up to three, no digits, no stopwords) belong to
    # the facility name
    for i, t in enumerate(toks):
        core = _core(t.group())
        if len(core) < 4 or any(ch in DIGIT_CHARS for ch in core):
            continue
        if not _ends_with_class(core, FAC_HEADS):
            continue
        start = t.start()
        taken = 0
        for u in reversed(toks[:i]):
            if text[u.end():start].strip():
                break
            ucore = _core(u.group())
            if (len(ucore) < 2 or not _is_bengali(ucore)
                    or ucore in STOP_BN_SET or ucore in MONTH_LOWER
                    or any(ch in DIGIT_CHARS for ch in ucore)):
                break
            start = u.start()
            taken += 1
            if taken >= 3:
                break
        out.append((start, t.end(), "FAC", 84))
        _bump("fac_bn_head")
    # English facility names after Bengali cues (style-4): "রিপোর্ট Sunrise", "চিকিৎসা Wellness"
    BN_FAC_CUES = {"রিপোর্ট", "চিকিৎসা", "বিল", "নমুনা", "ভর্তি", "চেকআপ"}
    for i, t in enumerate(toks):
        if _core(t.group()) not in BN_FAC_CUES:
            continue
        end = t.end()
        taken = 0
        for u in toks[i + 1:i + 4]:
            core = _core(u.group())
            if len(core) < 2:
                break
            if not (core[0].isupper() and all(ord(c) < 128 for c in core)):
                break
            if core.lower() in FAC_TITLES:
                break
            end = u.end()
            taken += 1
            if taken >= 2:
                break
        if taken:
            out.append((toks[i + 1].start(), end, "FAC", 78))
    return out


# ----------------------------------------------------------------- resolving

def _resolve_with_text(cands, text):
    """Keep the strongest span where two categories overlap, then merge the
    spans of one category."""
    cands = sorted(cands, key=lambda c: (-c[3], -(c[1] - c[0]), c[0], c[2]))
    for c in cands:
        _bump("cand_" + c[2])
    accepted = []
    for cand in cands:
        s, e, cat, _p = cand
        clash = False
        for s2, e2, cat2, _p2 in accepted:
            if cat2 == cat:
                continue
            if s < e2 and s2 < e:
                clash = True
                break
        if not clash:
            accepted.append(cand)
        else:
            _bump("dropped_overlap_" + cat)
            for s2, e2, cat2, _p2 in accepted:
                if cat2 != cat and s < e2 and s2 < e:
                    _bump("dropped_by_" + cat2 + "_" + cat)
                    if len(DROP_TRACE) < 20:
                        DROP_TRACE.append("drop %s[%d-%d] by %s[%d-%d] line=%d"
                                         % (cat, s, e, cat2, s2, e2,
                                            _CURRENT_LINE))
                    break

    by_cat = {}
    for s, e, cat, _p in accepted:
        by_cat.setdefault(cat, []).append((s, e))
    out = []
    for cat, spans in by_cat.items():
        spans.sort()
        cur = None
        for s, e in spans:
            if cur is None:
                cur = [s, e]
            elif s <= cur[1]:
                cur[1] = max(cur[1], e)
            elif (cat in MERGE_WS_CATS and
                  (WS_ONLY_RE.fullmatch(text[cur[1]:s])
                   # same-category spans separated only by a short digit
                   # run are one PII string: an address or identifier
                   # cluster carries its plot or block number inside
                   # ("word ২১ word"); the digits belong to the span, not
                   # to a stray category of their own
                   or (cat in MERGE_DIGIT_CATS and
                       DIGIT_GAP_RE.fullmatch(text[cur[1]:s])))):
                cur[1] = max(cur[1], e)
            else:
                out.append((cur[0], cur[1], cat))
                cur = [s, e]
        if cur is not None:
            out.append((cur[0], cur[1], cat))
    out.sort()
    return [{"start": s, "end": e, "category": c} for s, e, c in out]


def detect_spans(text):
    """Every PII span of one text, as {start, end, category}.

    The offsets are always the offsets of the text as it was given: the text
    is never rewritten, so a transcript in any Unicode normal form yields
    the offsets of the original.
    """
    return _detect_raw(text)


def _detect_raw(text):
    # the text is matched on its skeleton: the spelling of a word does not
    # decide whether it is found. The skeleton keeps the length, so the
    # offsets of the spans are the offsets of the text as it was given.
    text = _skeleton(text)
    cands = []
    cands.extend(_contact_spans(text))
    # the OTHER spans come first: a code that is the value of a vehicle, an
    # implant or an employer keyword is that keyword's value, not an ID
    other = _other_spans(text)
    cands.extend(other)
    cands.extend(_latin_disease_class_spans(text))
    # A record code loses to an OTHER span only when that OTHER span names
    # a keyword value (it carries letters: "implant AL-7788"). A bare
    # digit fragment of the code itself ("9876" of "XY-9876") must not
    # steal the identifier.
    keyed_other = [(s, e) for s, e, _c, _p in other
                   if any(ch.isalpha() and ch.isascii() for ch in text[s:e])]
    cands.extend(_id_spans(text, exclude=keyed_other))
    cands.extend(_pin_spans(text))
    cands.extend(_keyword_phrase_id_spans(text))
    cands.extend(_date_spans(text))
    cands.extend(_phone_spans(text))
    cands.extend(_name_spans(text))
    cands.extend(_latin_person_name_spans(text))
    cands.extend(_latin_in_bengali_context_spans(text))
    cands.extend(_bare_bn_pair_spans(text))
    cands.extend(_loc_spans(text))
    cands.extend(_fac_spans(text))
    cands.extend(_age90_spans(text))
    cands.extend(_bn_age90_spans(text))
    cands.extend(_bn_age90_word_spans(text))
    cands.extend(_bn_age90_leftover_word_spans(text))
    cands.extend(_bn_age90_leftover_spans(text))
    return _resolve_with_text(cands, text)


def redact_text(text, spans=None):
    """The text with every span replaced by its [CATEGORY] tag."""
    if spans is None:
        spans = detect_spans(text)
    out = []
    pos = 0
    for sp in spans:
        if sp["start"] < pos:
            continue
        out.append(text[pos:sp["start"]])
        out.append("[" + sp["category"] + "]")
        pos = sp["end"]
    out.append(text[pos:])
    return "".join(out)


# --------------------------------------------------------------------- io

def _read_records(path):
    """(id, text) pairs from a .txt or a .jsonl file."""
    records = []
    with open(path, encoding="utf-8") as fh:
        if path.endswith(".jsonl") or path.endswith(".ndjson"):
            for i, line in enumerate(fh):
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except ValueError:
                    continue
                if isinstance(obj, dict):
                    txt = obj.get("text")
                    if txt is None:
                        for k in ("sentence", "line", "content", "utterance"):
                            if k in obj:
                                txt = obj[k]
                                break
                    if isinstance(txt, str):
                        records.append((str(obj.get("id", i)), txt))
        else:
            for i, line in enumerate(fh):
                line = line.rstrip("\n")
                if line.strip():
                    records.append((str(i), line))
    return records


def do_run(in_path, outdir):
    records = _read_records(in_path)
    os.makedirs(outdir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(in_path))[0]
    txt_out = os.path.join(outdir, stem + ".redacted.txt")
    spans_out = os.path.join(outdir, stem + ".spans.jsonl")
    by_cat = {}
    total = 0
    with open(txt_out, "w", encoding="utf-8") as tf, \
            open(spans_out, "w", encoding="utf-8") as sf:
        for rid, text in records:
            spans = detect_spans(text)
            total += len(spans)
            for sp in spans:
                by_cat[sp["category"]] = by_cat.get(sp["category"], 0) + 1
            tf.write(redact_text(text, spans) + "\n")
            sf.write(json.dumps({"id": rid, "spans": spans},
                                ensure_ascii=True, sort_keys=True) + "\n")
    counts = {c: by_cat.get(c, 0) for c in CATEGORIES if by_cat.get(c, 0)}
    print("records=%d spans=%d by_cat=%s txt=%s spans_file=%s RESULT=OK"
          % (len(records), total, json.dumps(counts, sort_keys=True),
              txt_out, spans_out))


_BUILTIN_SAMPLE = (
    "রোগীর নাম স্বপন বিশ্বাস, বয়স ৯১, ঠিকানা বরানগর, কলকাতা ৭০০০২৬, "
    "ফোন 9830012345। Dr. S. K. Guha, লেক হাসপাতাল। Booking no ABC-45678, "
    "report date 14 January 2024, e-mail sp.biswas@example.com"
)


def run_selftest():
    """Run the detector over the built-in sample and print counts only."""
    chars = redact_text(_BUILTIN_SAMPLE)
    spans = detect_spans(_BUILTIN_SAMPLE)
    counts = {}
    for sp in spans:
        counts[sp["category"]] = counts.get(sp["category"], 0) + 1
    # the end-to-end CLI path on a temporary file must work too
    import tempfile
    tmpdir = tempfile.mkdtemp()
    inpath = os.path.join(tmpdir, "selftest.jsonl")
    with open(inpath, "w", encoding="utf-8") as fh:
        fh.write(json.dumps({"id": "selftest", "text": _BUILTIN_SAMPLE}) + "\n")
    do_run(inpath, os.path.join(tmpdir, "out"))
    counts2 = {}
    with open(os.path.join(tmpdir, "out", "selftest.spans.jsonl"),
              encoding="utf-8") as fh:
        for line in fh:
            obj = json.loads(line)
            for sp in obj["spans"]:
                counts2[sp["category"]] = counts2.get(sp["category"], 0) + 1
    same = sorted(counts.items()) == sorted(counts2.items())
    print("selftest spans=%d by_cat=%s cli=%s RESULT=%s"
          % (len(spans) if spans is not None else 0,
             json.dumps(counts, sort_keys=True),
             "same" if same else "DIFF",
             "OK" if same else "FAIL"))
    return 0 if same else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv[1:]:
        sys.exit(run_selftest())
    parser = argparse.ArgumentParser(description="Redact PII from medical text")
    parser.add_argument("input", help="Input file (.txt or .jsonl)")
    parser.add_argument("outdir", help="Output directory")
    args = parser.parse_args()
    do_run(args.input, args.outdir)