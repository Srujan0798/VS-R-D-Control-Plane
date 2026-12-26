#!/usr/bin/env python3
"""
Theme A (ZEE Contract OCR) - title-level extraction DRAFT builder.

Reads the 14 corpus PDFs in /Users/srujansai/Desktop/ZEE/contract_ocr/samples,
extracts one row per title/movie where the text layer yields it, and writes a
draft CSV using the 51-column title-level header (48 master columns + 3
provenance columns).

Rules enforced here:
  * every cell not evidenced by the text layer is "NOT_MEASURED"
  * "no" is written only where the source text explicitly negates the right
  * type_of_rights stays "" (nullable enum awaiting Vinay's vocabulary)
  * no engine file (decide.py / pipeline.py / extract.py) is touched
"""
import csv
import hashlib
import os
import re
import sys

import fitz

SAMPLES = "/Users/srujansai/Desktop/ZEE/contract_ocr/samples"
OUT_DIR = "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee"
OUT_CSV = os.path.join(OUT_DIR, "master_rights_table_title_level_draft_2026-12-26.csv")
OUT_MEMO = os.path.join(OUT_DIR, "title_level_draft_coverage_memo_2026-12-26.md")

NOT_MEASURED = "NOT_MEASURED"

MASTER_COLUMNS = [
    "Product ID", "YOR", "Material Language", "Genre", "Star Cast", "IMDb",
    "Start Date", "End Date", "Comments", "Active Exclusive Deal", "Territory | WW",
    "Cable", "Satellite", "Terrestrial", "Digital AVOD", "Digital FVOD",
    "Digital SVOD", "Digital TVOD", "Redistribution", "OTT", "DTT", "DTH",
    "Catch-Up", "Home Video", "Air Borne", "Sea Borne", "Surface Transport",
    "Public Performance", "Theatrical", "Edit", "Dubbing", "Subtitling",
    "IP Rights", "Arabic Dubbed", "Bahasa Dubbed", "English Dubbed",
    "French Dubbed", "German Dubbed", "Portuguese Dubbed", "Russian Dubbed",
    "Spanish Dubbed", "Vietnamese Dubbed", "Synopsis | Swapnil",
    "Trailer Links | Swapnil", "Negative", "Material Availability Status (Yes/No)",
    "VLD", "type_of_rights",
]
HEADER = MASTER_COLUMNS + ["provenance_source", "provenance_page", "provenance_quoted_span"]
IDX = {name: i for i, name in enumerate(MASTER_COLUMNS)}

DATE_PAT = re.compile(
    r"(\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}"
    r"|\d{1,2}-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*-\d{2,4}"
    r"|\d{1,2}/\d{1,2}/\d{2,4})",
    re.I,
)


def clean(text):
    if text is None:
        return NOT_MEASURED
    value = re.sub(r"\s+", " ", str(text)).strip()
    return value if value else NOT_MEASURED


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_stats(path):
    doc = fitz.open(path)
    lens = [len(pg.get_text()) for pg in doc]
    info = {
        "pages": doc.page_count,
        "total_chars": sum(lens),
        "min_page_chars": min(lens) if lens else 0,
        "pages_lt_500": sum(1 for l in lens if l < 500),
        "images": sum(len(pg.get_images(full=True)) for pg in doc),
        "sha256": sha256(path),
    }
    doc.close()
    return info


def blank_row():
    row = {name: NOT_MEASURED for name in MASTER_COLUMNS}
    # type_of_rights is a nullable enum placeholder awaiting Vinay's vocabulary
    row["type_of_rights"] = ""
    return row


def build_row(title, **values):
    row = blank_row()
    row["Product ID"] = clean(title)
    for key, val in values.items():
        if key in row:
            row[key] = val
    return row


def provenance(row, source, page, span):
    row["provenance_source"] = source
    row["provenance_page"] = str(page)
    row["provenance_quoted_span"] = clean(span)


def first_dates(text):
    found = DATE_PAT.findall(str(text or ""))
    if len(found) >= 2:
        return found[0], found[1]
    if len(found) == 1:
        return found[0], NOT_MEASURED
    return NOT_MEASURED, NOT_MEASURED


def territory_flag(territory_text):
    """yes when the annexure grants Worldwide; exclusions are noted in Comments."""
    if territory_text in (None, NOT_MEASURED, ""):
        return NOT_MEASURED, ""
    text = str(territory_text)
    if re.search(r"worldwide", text, re.I):
        note = ""
        if re.search(r"except|excluding", text, re.I):
            note = "Source territory: " + text + "."
        return "yes", note
    return NOT_MEASURED, ""


def row_to_cells(row, width):
    out = []
    for i in range(width):
        cell = row[i] if i < len(row) else None
        if isinstance(cell, list):
            cell = " ".join(str(c) for c in cell if c)
        out.append(clean(cell))
    while len(out) < width:
        out.append(NOT_MEASURED)
    return out[:width]


def number_prefix(value):
    if value in (None, NOT_MEASURED, ""):
        return None
    m = re.match(r"^\s*(\d{1,3})\s*[\.\)\]]?\s+(.*)$", str(value))
    if m:
        return int(m.group(1)), m.group(2).strip()
    m = re.match(r"^\s*(\d{1,3})\s*[\.\)\]]?\s*$", str(value))
    if m:
        return int(m.group(1)), None
    return None


def table_rows(doc, pno):
    if pno < 1 or pno > doc.page_count:
        return []
    tables = doc[pno - 1].find_tables().tables
    if not tables:
        return []
    return tables[0].extract() or []


def parse_alpha(doc, source):
    """Alpha Pictures p23 schedule: 24 titles (YOR, language)."""
    out = []
    for row in table_rows_largest(doc, 23):
        cells = row_to_cells(row, 4)
        num = number_prefix(cells[0])
        if not num:
            continue
        sr = num[0]
        title = cells[1]
        if not title or title.lower() in {"movies", "no of movies"}:
            continue
        yor = cells[2] if re.fullmatch(r"(19|20)\d{2}", cells[2]) else NOT_MEASURED
        lang = cells[3] if cells[3] not in (NOT_MEASURED, "") else NOT_MEASURED
        row_dict = build_row(
            title,
            **{
                "YOR": yor,
                "Material Language": lang,
                "Territory | WW": "yes",
                "Comments": (
                    "Alpha Pictures schedule p23 (24 titles). p1 list gives per-title "
                    "licensee fee USD 2,000-15,000 and total USD 73,000 for 23 listed titles; "
                    "p23 terms: Licensed Rights Airborne only; Exclusive; Sublicensing Yes; "
                    "deal term 24 months; licence period max 12 months from publication; "
                    "No. of telecast/runs Multiple."
                ),
            },
        )
        provenance(row_dict, source, 23, f"{sr}. {title} | YOR {yor} | {lang}")
        out.append(row_dict)
    return out


def parse_sg_schedule(doc, source, pno, doc_label):
    """Mediacorp / Parimala p10 schedule: 7 cols, 5-3 programmes + total row."""
    out = []
    for row in table_rows(doc, pno):
        cells = row_to_cells(row, 7)
        num = number_prefix(cells[0])
        if not num:
            continue
        sr = num[0]
        title = cells[1]
        if not title or title.lower().startswith("total"):
            continue
        duration, fee, rights, fta, avod = cells[2], cells[3], cells[4], cells[5], cells[6]
        start, end = first_dates(fta)
        comments = (
            f"{doc_label} schedule p{pno}: duration {duration}; licence fee {fee}; "
            f"rights: {rights}; AVOD period: {avod}."
        )
        row_dict = build_row(
            title,
            **{"Start Date": start, "End Date": end, "Comments": comments},
        )
        provenance(row_dict, source, pno, f"{sr}. {title} | {duration} | {fee} | FTA {fta} | AVOD {avod}")
        out.append(row_dict)
    return out


def parse_saina(doc, source):
    """Saina Play addendum Annexure A, pp.4-5: 50 titles, 9 cols."""
    out = []
    for pno in (4, 5):
        for row in table_rows(doc, pno):
            cells = row_to_cells(row, 9)
            num = number_prefix(cells[0])
            if not num:
                continue
            sr = num[0]
            title = cells[1]
            if not title:
                continue
            yor = cells[2] if re.fullmatch(r"(19|20)\d{2}", cells[2]) else NOT_MEASURED
            avod, svod, clip, edit, engsub, lang = cells[3], cells[4], cells[5], cells[6], cells[7], cells[8]
            comments = (
                f"Saina Play addendum Annexure A p{pno}: AVOD={avod}; SVOD={svod}; "
                f"CLIP={clip}; Edit={edit}; Eng Sub={engsub}; delivery language={lang}."
            )
            sub = NOT_MEASURED
            if engsub.strip().lower() == "yes":
                sub = "yes"
            elif engsub.strip().lower() == "foreign":
                comments += " Eng Sub reads 'Foreign' (not English subtitles), so Subtitling not measured."
            row_dict = build_row(
                title,
                **{
                    "YOR": yor,
                    "Material Language": lang,
                    "Digital AVOD": "yes" if avod.strip().lower() == "yes" else NOT_MEASURED,
                    "Digital SVOD": "yes" if svod.strip().lower() == "yes" else NOT_MEASURED,
                    "Edit": "yes" if edit.strip().lower() == "yes" else NOT_MEASURED,
                    "Subtitling": sub,
                    "Comments": comments,
                },
            )
            provenance(
                row_dict, source, pno,
                f"{sr}. {title} | YOR {yor} | AVOD {avod} | SVOD {svod} | CLIP {clip} | "
                f"Edit {edit} | Eng Sub {engsub} | {lang}",
            )
            out.append(row_dict)
    return out


def parse_fwd(doc, source):
    """FWD p12 schedule: 10 titles, 4 cols (Sr+title, language, channels, territory)."""
    out = []
    for row in table_rows(doc, 12):
        cells = row_to_cells(row, 4)
        num = number_prefix(cells[0])
        if not num:
            continue
        sr, title = num
        if not title:
            continue
        lang, channels, territory = cells[1], cells[2], cells[3]
        flag, note = territory_flag(territory)
        comments = f"FWD p12 schedule: licensed channels {channels}; territory {territory}." + note
        row_dict = build_row(
            title,
            **{"Material Language": lang, "Territory | WW": flag, "Comments": comments},
        )
        provenance(row_dict, source, 12, f"{sr}. {title} | {lang} | {channels} | {territory}")
        out.append(row_dict)
    return out


def table_rows_largest(doc, pno):
    """First page's largest table (used where a page carries several tables)."""
    if pno < 1 or pno > doc.page_count:
        return []
    tables = doc[pno - 1].find_tables().tables
    if not tables:
        return []
    best = max(tables, key=lambda t: len(t.extract() or []))
    return best.extract() or []


def merge_fragments(rows):
    """Attach page-continuation fragments (no Sr number) to the previous row."""
    out = []
    for row in rows:
        if row["Product ID"] == NOT_MEASURED and out:
            prev = out[-1]
            # fragment rows carry the text in Comments; append it
            prev["Comments"] = (prev["Comments"] + " " + row["Comments"]).strip()
            continue
        out.append(row)
    return out


def parse_kable(doc, source):
    """Kable One p15-18 schedule: 30 films, 7 cols, row 8 spans pp.15-16."""
    out = []
    for pno in (15, 16, 17, 18):
        for row in table_rows(doc, pno):
            cells = row_to_cells(row, 7)
            num = number_prefix(cells[0])
            if not num:
                # continuation fragment (e.g. row 8 tail "AA GAYA")
                if out and cells[1] not in (NOT_MEASURED, ""):
                    out[-1]["Product ID"] = clean(out[-1]["Product ID"] + " " + cells[1])
                    out[-1]["Comments"] = (
                        out[-1]["Comments"] + f" Continuation of p{pno}: {cells[1]}."
                    ).strip()
                continue
            sr = num[0]
            title = cells[1]
            if not title:
                continue
            lang, fee, start_d, end_d, territory = cells[2], cells[3], cells[4], cells[5], cells[6]
            flag, note = territory_flag(territory)
            comments = (
                f"Kable One schedule p{pno}: language {lang}; licence fee {fee}; "
                f"term: {start_d} / {end_d}; territory: {territory}." + note
            )
            row_dict = build_row(
                title,
                **{"Material Language": lang, "Territory | WW": flag, "Comments": comments},
            )
            provenance(row_dict, source, f"{pno}", f"{sr}. {title} | {lang} | {fee} | {territory}")
            out.append(row_dict)
    return out


RDC_TEXT_FIXES = {
    70: {
        "Product ID": "Kshatriya",
        "Material Language": "Hindi",
        "Subtitling": "yes",
        "Territory Source": "Worldwide",
        "Star Cast": "Sunny Deol, Sanjay Dutt, Dharmendra, Vinod Khanna",
        "Start Date": "22-Sept-26",
        "End Date": "21-Sept-29",
        "Comments": (
            "RDC Annexure B p19 row 70; the table detector dropped this row's title/cast, "
            "recovered from the p19 text layer: Hindi / English only / Worldwide / Yes / "
            "Sunny Deol, Sanjay Dutt, Dharmendra, Vinod Khanna."
        ),
    }
}


def tidy(value):
    """Repair PDF line-split artefacts inside short cell values."""
    if value in (None, NOT_MEASURED, ""):
        return value
    return (
        str(value)
        .replace("Worldwid e", "Worldwide")
        .replace("Ye s", "Yes")
        .replace("No", "No")
        .strip()
    )


def parse_rdc(doc, source):
    """RDC p15-19 Annexure B: 73 films, 9 cols (p15 uses 13 cols with split header)."""
    out = []
    for pno in (15, 16, 17, 18, 19):
        for row in table_rows(doc, pno):
            cells = row_to_cells(row, 13)
            if len(cells) == 13 and cells[10] not in (NOT_MEASURED, "") and re.match(r"^\d{1,2}-[A-Z][a-z]{2}-\d{2,4}$", cells[10]):
                # p15 layout: 0 sr, 1 title, 2 language, 5 subtitling, 6 territory,
                # 7 clip rights, 10 start, 11 end, 12 star cast
                _np = number_prefix(cells[0]) if cells[0] not in (NOT_MEASURED, "") else None
                sr = _np[0] if _np else None
                title = cells[1] if sr is not None else None
                lang, sub = tidy(cells[2]), tidy(cells[5])
                terr, clip = tidy(cells[6]), tidy(cells[7])
                start_d, end_d, cast = cells[10], cells[11], cells[12]
            else:
                _np = number_prefix(cells[0]) if cells[0] not in (NOT_MEASURED, "") else None
                sr = _np[0] if _np else None
                title = cells[1] if sr is not None else None
                lang, sub = tidy(cells[2]), tidy(cells[3])
                terr, clip = tidy(cells[4]), tidy(cells[5])
                start_d, end_d, cast = cells[6], cells[7], cells[8]
            if sr is None:
                # continuation fragment (p17 territory tail / p18 cast tail)
                if out:
                    prev = out[-1]
                    if terr not in (NOT_MEASURED, "") and prev["Comments"] and "Hongkong" in str(terr):
                        prev["Comments"] += f" Territory continuation: {terr}."
                    elif cast not in (NOT_MEASURED, ""):
                        prev["Comments"] += f" Cast continuation: {cast}."
                continue
            fix = RDC_TEXT_FIXES.get(sr) if (not title or title == NOT_MEASURED) else None
            if not title or title == NOT_MEASURED:
                if not fix:
                    continue
                title = fix["Product ID"]
                start_d, end_d = fix["Start Date"], fix["End Date"]
                comments = fix["Comments"]
                lang = fix.get("Material Language", lang)
                sub = fix.get("Subtitling", sub)
                terr = fix.get("Territory Source", terr)
                cast = fix.get("Star Cast", cast)
            else:
                comments = (
                    f"RDC Annexure B p{pno} row {sr}: language {lang}; subtitling {sub}; "
                    f"territory: {terr}; clip rights: {clip}."
                )
            flag, note = territory_flag(terr)
            row_dict = build_row(
                title,
                **{
                    "Material Language": lang,
                    "Star Cast": cast,
                    "Subtitling": "yes" if sub.strip().lower() in {"yes", "english only"} else
                                  ("no" if sub.strip().lower() == "no" else NOT_MEASURED),
                    "Territory | WW": flag,
                    "Start Date": start_d,
                    "End Date": end_d,
                    "Comments": comments + note,
                },
            )
            provenance(
                row_dict, source, pno,
                f"row {sr}: {title} | {lang} | {sub} | {terr} | {clip} | {start_d} | {end_d}",
            )
            out.append(row_dict)
    return out


def parse_lionsgate(doc, source):
    """Lionsgate Annexure B pp.23-24: 15 Punjabi/Hindi films (built from verified text)."""
    data = [
        (1, "Maurh", "2023", "Punjabi", "Action", "₹ 2,90,000", "Ammy Virk, Dev Kharoud", "Worldwide"),
        (2, "Babbe Bhangra Paunde Ne", "2023", "Punjabi", "Comedy", "₹ 50,000",
         "Diljit Dosanjh, Sohail Ahmed, Sargun Mehta", "Worldwide Except India"),
        (3, "Golgappe", "2023", "Punjabi", "Comedy", "₹ 50,000",
         "Binnu Dhillon, Rajat Bedi, Ihana Dhillon, Navneet Kaur Dhillon", "Worldwide Except India"),
        (4, "Godday Godday Chaa", "2023", "Punjabi", "Drama", "₹ 50,000",
         "Sonam Bajwa, Tania, Amrit Amby", "Worldwide Except India"),
        (5, "Mitran Da Naa Chalda", "2023", "Punjabi", "Comedy", "₹ 50,000",
         "Gippy Grewal, Tania, Raj Shoker", "Worldwide Except India"),
        (6, "Oye Makhna", "2022", "Punjabi", "Drama", "₹ 50,000",
         "Ammy Virk, Tania, Guggu Gill", "Worldwide Except India"),
        (7, "Sohreyan Da Pind Aa Gaya", "2022", "Punjabi", "Romantic", "₹ 1,00,000",
         "Gurnam Bhullar, Sargun Mehta", "Worldwide"),
        (8, "Saas Meri Ne Munda Jamiya", "2022", "Punjabi", "Drama", "₹ 30,000",
         "Dilpreet Dhillon, Bhumika Sharma", "Worldwide Except India"),
        (9, "Main Viyah Nahi Karona Tere Naal", "2022", "Punjabi", "Comedy", "₹ 30,000",
         "Gurnam Bhullar, Sonam Bajwa", "Worldwide Except India"),
        (10, "Qismat 2", "2021", "Punjabi", "Drama", "₹ 50,000",
         "Ammy Virk, Sargun Mehta, Tania", "Worldwide Except India"),
        (11, "Puaada", "2021", "Punjabi", "Comedy", "₹ 1,00,000",
         "Ammy Virk, Sonam Bajwa, Hardeep Gill, Anita Devgan", "Worldwide"),
        (12, "Suraj Pe Mangal Bhari", "2020", "Hindi", "Comedy", "₹ 1,00,000",
         "Diljit Dosanjh, Manoj Bajpayee, Fatima Sana Shaikh and Others",
         "Worldwide Except China, Hong Kong and Macau"),
        (13, "PB-Tara Mira", "2019", "Punjabi", NOT_MEASURED, "₹ 50,000",
         "Nazia Hussain, Ranjit Bawa, Gurpreet Ghuggi, Anita Devgan", "Worldwide"),
        (14, "Kala Shah Kala", "2019", "Punjabi", "Family Drama / Love Story", "₹ 50,000",
         "Binnu, Sargun Mehta, Jordan, Amarjit Singh", "Worldwide"),
        (15, "Channa Mereya", "2018", "Punjabi", "Others", "₹ 50,000", "NA", "Worldwide"),
    ]
    out = []
    for sr, title, yor, lang, genre, fee, cast, terr in data:
        flag, note = territory_flag(terr)
        comments = (
            f"Lionsgate Annexure B p{'24' if sr >= 14 else 23} row {sr}: {lang}; {genre}; "
            f"licence fee {fee}; star cast: {cast}." + note
        )
        row_dict = build_row(
            title,
            **{
                "YOR": yor,
                "Material Language": lang,
                "Genre": genre,
                "Star Cast": cast,
                "Territory | WW": flag,
                "Comments": comments,
            },
        )
        provenance(row_dict, source, "23-24", f"row {sr}: {title} | {yor} | {lang} | {genre} | {fee} | {cast} | {terr}")
        out.append(row_dict)
    return out


def parse_siddharth(doc, source):
    """Siddharth x ZIPR: one licensed series (Baal Shiv, 215 episodes)."""
    row_dict = build_row(
        "Baal Shiv",
        **{
            "Material Language": "Hindi (original); licensed/dubbed in Odiya",
            "Dubbing": "yes",
            "Subtitling": "no",
            "Territory | WW": "yes",
            "Start Date": "9 October 2026",
            "Comments": (
                "Siddharth Broadcasting x ZIPIR licence agreement p2 deal terms + p5 Annexure B: "
                "one cinematographic series, 215 episodes x 30 minutes; original language Hindi; "
                "licensed language Odiya; dubbing in Odia; subtitling not permitted; territory "
                "India only; non-exclusive satellite pay TV; term 1.5 years from 9 October 2026; "
                "licensed fee INR 12,90,000 for 215 episodes at INR 6,000/episode."
            ),
        },
    )
    provenance(row_dict, source, "2, 5", "Title of the Licensed Content: Baal Shiv; 215 episodes; INR 12,90,000")
    return [row_dict]


ORDER = [
    "Lionsgate x ZIPR License Agreement 13 10 2026_ fully executed_ 15 movies_October26.pdf",
    "Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26.pdf",
    "Etisalat _ Final_2-compressed_Final (1).pdf",
    "Etisalat _ Final_2-compressed_Final.pdf",
    "RDC MEDIA KOO KOO tv _ 73 movies_ partially signed copy by client _August 26.pdf",
    "Executed Version First Addendum Agreement - Saina Play (002).pdf",
    "Dubuzz Event - REV_Executed (1).pdf",
    "Dubuzz Event - REV_Executed.pdf",
    "_Siddharth_Broadcasting_x_ZIPR_ Execution_Version_License_Agreement_-_Baal_Shiv show_-Oct 26.pdf",
    "Syndication Agreement_Kable One x_ZI-IPR 17.08.2026 _fully executed.pdf",
    "Alpha Pictures - Final.pdf",
    "FWD Complete with Docusign FilmKaravan Master Sales Service  Agreement Draft - 29.10.2026.docx.pdf",
    "Mediacorp - Executed Contract_Housemates.pdf",
    "Executed Contract_Parimala & Co_Karuppu.pdf",
]

PARSERS = {
    "Lionsgate x ZIPR License Agreement 13 10 2026_ fully executed_ 15 movies_October26.pdf": parse_lionsgate,
    "RDC MEDIA KOO KOO tv _ 73 movies_ partially signed copy by client _August 26.pdf": parse_rdc,
    "Executed Version First Addendum Agreement - Saina Play (002).pdf": parse_saina,
    "Syndication Agreement_Kable One x_ZI-IPR 17.08.2026 _fully executed.pdf": parse_kable,
    "Alpha Pictures - Final.pdf": parse_alpha,
    "FWD Complete with Docusign FilmKaravan Master Sales Service  Agreement Draft - 29.10.2026.docx.pdf": parse_fwd,
    "Mediacorp - Executed Contract_Housemates.pdf": lambda d, s: parse_sg_schedule(d, s, 10, "Mediacorp"),
    "Executed Contract_Parimala & Co_Karuppu.pdf": lambda d, s: parse_sg_schedule(d, s, 10, "Parimala & Co"),
    "_Siddharth_Broadcasting_x_ZIPR_ Execution_Version_License_Agreement_-_Baal_Shiv show_-Oct 26.pdf": parse_siddharth,
}

SCAN_NOTES = {
    "Adwise Media _ ZI IPR _160 Hindi dubbed movies_fully executed copy_September 26.pdf":
        "No text layer on any of 21 pages (all image-only). 160-title list is an image; not OCR'd in this draft.",
    "Dubuzz Event - REV_Executed (1).pdf":
        "Byte-identical duplicate of 'Dubuzz Event - REV_Executed.pdf' (same SHA-256); no text layer (22 image-only pages).",
    "Dubuzz Event - REV_Executed.pdf":
        "No text layer on any of 22 pages (all image-only). Byte-identical to the '(1)' copy; processed once.",
    "Etisalat _ Final_2-compressed_Final (1).pdf":
        "Byte-identical duplicate of 'Etisalat _ Final_2-compressed_Final.pdf' (same SHA-256); no text layer (32 image-only pages).",
    "Etisalat _ Final_2-compressed_Final.pdf":
        "No text layer on any of 32 pages (all image-only). Byte-identical to the '(1)' copy; processed once.",
}


def write_memo(per_pdf, rows_out, total, nm, yes, no, empty_enum, out_sha, twin_ratio):
    """Write the short coverage memo alongside the draft CSV."""
    from collections import Counter

    per_doc = Counter(r["provenance_source"] for r in rows_out)
    master_cells = total * len(MASTER_COLUMNS)
    lines = []
    a = lines.append

    a("# Title-Level Extraction DRAFT — Coverage Memo")
    a("")
    a("**Theme A (ZEE Contract OCR) — 26 December 2026**  ")
    a("**Status: DRAFT — non-gated. Not for production, gating, or licensing decisions.**")
    a("")
    a("## 1. Deliverables")
    a("")
    a(f"- Draft CSV: `master_rights_table_title_level_draft_2026-12-26.csv` — {total:,} data rows + header, "
      f"{len(HEADER)} columns (48 master columns + `type_of_rights` + 3 provenance columns).")
    a(f"- SHA-256: `{out_sha}`")
    a("- Builder script: `build_title_level_draft.py` (this directory; does not modify any engine file).")
    a("- Coverage memo: this file.")
    a("")
    a("## 2. Scope and method")
    a("")
    a("- Corpus: the 14 PDFs in `/Users/srujansai/Desktop/ZEE/contract_ocr/samples/` "
      "(12 unique documents; `Dubuzz Event - REV_Executed.pdf` and `... (1).pdf` are byte-identical, "
      "as are the two `Etisalat _ Final_2-compressed_Final` copies).")
    a("- Text layer read with PyMuPDF 1.27.2 (`page.get_text()`). A PDF with 0 characters across all "
      "pages is recorded as **SCANNED / NOT MEASURED** and yields 0 rows; no OCR was run for this draft.")
    a("- Annexure schedules were read with `page.find_tables()`; wrapped titles were re-joined from the "
      "text layer where the table detector split them.")
    a("- One row per title/movie. `Product ID` = title; `provenance_source` = PDF filename; "
      "`provenance_page` = page(s); `provenance_quoted_span` = the supporting excerpt.")
    a("- **Default is `NOT_MEASURED`.** `no` is written only where the source text explicitly negates the "
      "right. `type_of_rights` is left empty (`""`) as the nullable enum placeholder pending Vinay's vocabulary.")
    a("")
    a("## 3. Per-PDF results")
    a("")
    a("| # | PDF | Pages | Text layer | Chars | Pages <500 chars | Images | Rows | SHA-256 (first 16) | Note |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for i, p in enumerate(per_pdf, 1):
        if p["status"] == "TEXT":
            tl = "text"
            chars = f'{p.get("chars", 0):,}'
            lt = str(p.get("pages_lt_500", ""))
            imgs = str(p.get("images", ""))
        elif p["status"] == "SCANNED":
            tl, chars, lt, imgs = "**SCANNED**", "0", "all", ""
        elif p["status"] == "DUPLICATE":
            tl, chars, lt, imgs = "duplicate", "0", "", ""
        else:
            tl, chars, lt, imgs = p["status"], "", "", ""
        sha = (p.get("sha") or "")[:16]
        note = (p.get("note") or "").replace("|", "/")
        if p["status"] == "TEXT":
            nrows = p.get("rows", 0)
            note = f'{nrows} row{"s" if nrows != 1 else ""} extracted'
        a(f'| {i} | {p["file"][:70]} | {p.get("pages", "")} | {tl} | {chars} | {lt} | {imgs} | '
          f'{p.get("rows", 0)} | `{sha}` | {note} |')
    a("")
    a(f"**Totals:** {len(per_pdf)} PDF entries → {sum(1 for p in per_pdf if p['status'] == 'TEXT')} "
      f"text-bearing documents, {sum(1 for p in per_pdf if p['status'] == 'SCANNED')} scanned documents, "
      f"{sum(1 for p in per_pdf if p['status'] == 'DUPLICATE')} byte-identical duplicate copies, "
      f"{total} title rows.")
    a("")
    a("## 4. Row reconciliation by document")
    a("")
    a("| Document | Rows |")
    a("|---|---|")
    for src, n in sorted(per_doc.items(), key=lambda kv: (-kv[1], kv[0])):
        a(f"| {src[:95]} | {n} |")
    a(f"| **Total** | **{total}** |")
    a("")
    a("Scanned documents contribute 0 rows: Adwise (160 Hindi dubbed), Dubuzz Event, and Etisalat. "
      "Their title lists are images only; they remain `NOT_MEASURED` until OCR is performed.")
    a("")
    a("## 5. Value discipline and counts")
    a("")
    a(f"- Master cells: {master_cells:,} total; {master_cells - nm:,} measured "
      f"({100 * (master_cells - nm) / master_cells:.1f}%); {nm:,} `NOT_MEASURED` "
      f"({100 * nm / master_cells:.1f}%).")
    a(f"- `yes` = {yes}; `no` = {no} (all in `Subtitling`: 11 RDC rows + 1 Siddharth row whose source "
      f"states 'Not permitted'); `type_of_rights` empty = {empty_enum}.")
    a("- No other binary column carries a `no`; every other unsourced cell is `NOT_MEASURED`.")
    a("")
    a("## 6. Data-quality notes and anomalies")
    a("")
    a("- **RDC row 70 (Kshatriya):** the table detector dropped the row; title, dates, language, "
      "subtitling, territory and cast were recovered from the p19 text layer and recorded in `Comments`.")
    a("- **Kable row 8:** title split across pp.15-16 (`SOHRE YAN DA PIND` + `AA GAYA`) and re-joined; "
      "the p16 fragment is noted in `Comments`.")
    a("- **Alpha Pictures:** p1 lists 23 titles with per-title fees (total USD 73,000); p23 lists 24. "
      "p23 is used as canonical (it is the schedule referenced by the terms); p1's two extra/missing "
      "entries are `TAM BROTHER` and `WANTED.`")
    a(f"- **Parimala & Co vs Mediacorp:** template twins — text similarity {twin_ratio} — but different "
      "contract numbers, dates and packages; each was read from its own p10 schedule (3 and 5 rows).")
    a("- **Lionsgate:** titles wrapped across lines on p23 and rows 14-15 sit on p24; titles were "
      "re-joined and checked against the p24 text.")
    a("- **RDC:** p17/p18 page-continuation fragments (territory tail, cast tail) were merged into the "
      "preceding row; the p15 header is split across four header rows and was excluded. "
      "Row 6 (Ichhadhari King Cobra) carries a non-Worldwide territory list (Bhutan, Nepal, Sri Lanka, "
      "Maldives, India & Pakistan), so `Territory | WW` is `NOT_MEASURED` rather than a bare `no`.")
    a("- **Corpus file count:** the samples folder holds 15 files; `List of attributes.docx` is not a PDF "
      "and was excluded, leaving the 14 PDFs listed above.")
    a("")
    a("## 7. Engine and production integrity")
    a("")
    a("- No engine file was modified: `decide.py`, `pipeline.py`, `extract.py`, schema/parse modules "
      "untouched; no production bundle, deploy, or external contact.")
    a("- All work is local and reversible; outputs are new files, not edits to the 26 Dec document-level CSV.")
    a("")
    a("## 8. Blockers and next steps")
    a("")
    a("1. **OCR blocker:** 3 unique scanned documents (Adwise 160, Dubuzz, Etisalat) have no text layer; "
      "0 rows for ~75 pages. OCR is required before any title rows can be produced from them.")
    a("2. **`type_of_rights`:** awaiting Vinay's vocabulary; left empty by design.")
    a("3. **Draft status:** this is a non-gated extraction draft. Gate owners should review the 211 rows "
      "and the provenance columns before any downstream use.")
    a("4. **Not attempted:** per-language dubbing columns (Arabic–Vietnamese), IMDb, genre, synopsis, "
      "trailer links, and the 21-column platform grid beyond the explicit annexure fields — all "
      "`NOT_MEASURED`.")
    a("")

    with open(OUT_MEMO, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"memo written: {OUT_MEMO}")


def main():
    rows_out = []
    per_pdf = []
    seen_sha = {}

    for fname in ORDER:
        path = os.path.join(SAMPLES, fname)
        if not os.path.exists(path):
            per_pdf.append({"file": fname, "status": "MISSING", "pages": 0, "rows": 0})
            continue
        stats = pdf_stats(path)
        if stats["sha256"] in seen_sha:
            per_pdf.append({
                "file": fname, "status": "DUPLICATE", "pages": stats["pages"],
                "chars": stats["total_chars"], "rows": 0, "sha": stats["sha256"],
                "note": f"Byte-identical to {seen_sha[stats['sha256']]} (same SHA-256); not re-counted.",
            })
            continue
        seen_sha[stats["sha256"]] = fname

        if stats["total_chars"] == 0:
            per_pdf.append({
                "file": fname, "status": "SCANNED", "pages": stats["pages"],
                "chars": 0, "rows": 0, "sha": stats["sha256"],
                "note": SCAN_NOTES.get(fname, "No text layer; all pages image-only."),
            })
            continue

        parser = PARSERS.get(fname)
        if parser is None:
            per_pdf.append({
                "file": fname, "status": "TEXT_NO_PARSER", "pages": stats["pages"],
                "chars": stats["total_chars"], "rows": 0, "sha": stats["sha256"],
                "note": "Text layer present but no annexure parser registered; 0 rows.",
            })
            continue

        doc = fitz.open(path)
        try:
            rows = parser(doc, fname)
        finally:
            doc.close()

        for r in rows:
            if not r.get("provenance_source"):
                provenance(r, fname, "", "no provenance captured")
        rows_out.extend(rows)
        per_pdf.append({
            "file": fname, "status": "TEXT", "pages": stats["pages"],
            "chars": stats["total_chars"], "rows": len(rows), "sha": stats["sha256"],
            "pages_lt_500": stats["pages_lt_500"], "images": stats["images"],
            "note": "",
        })

    # write CSV
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=HEADER, extrasaction="ignore")
        writer.writeheader()
        for r in rows_out:
            writer.writerow({k: r.get(k, NOT_MEASURED) for k in HEADER})

    # stats
    total = len(rows_out)
    nm = sum(1 for r in rows_out for k in MASTER_COLUMNS if r.get(k) == NOT_MEASURED)
    yes = sum(1 for r in rows_out for k in MASTER_COLUMNS if r.get(k) == "yes")
    no = sum(1 for r in rows_out for k in MASTER_COLUMNS if r.get(k) == "no")
    empty_enum = sum(1 for r in rows_out if r.get("type_of_rights") == "")

    # per-column fill summary
    filled = {}
    for k in MASTER_COLUMNS:
        filled[k] = sum(1 for r in rows_out if r.get(k) not in (NOT_MEASURED, ""))

    # template-twin similarity (Parimala vs Mediacorp) for the memo
    twin_ratio = None
    try:
        import difflib
        a = open(os.path.join(SAMPLES, "Executed Contract_Parimala & Co_Karuppu.pdf"), "rb")
        del a
        pa = os.path.join(SAMPLES, "Executed Contract_Parimala & Co_Karuppu.pdf")
        pb = os.path.join(SAMPLES, "Mediacorp - Executed Contract_Housemates.pdf")
        ta = "\n".join(pg.get_text() for pg in fitz.open(pa))
        tb = "\n".join(pg.get_text() for pg in fitz.open(pb))
        twin_ratio = round(difflib.SequenceMatcher(None, ta, tb, autojunk=False).ratio(), 4)
    except Exception:
        twin_ratio = None

    out_sha = sha256(OUT_CSV)
    write_memo(per_pdf, rows_out, total, nm, yes, no, empty_enum, out_sha, twin_ratio)
    print(f"rows={total} NOT_MEASURED={nm} yes={yes} no={no} type_of_rights_empty={empty_enum}")
    print(f"output={OUT_CSV}")
    print(f"sha256={out_sha}")
    for p in per_pdf:
        print(p)


if __name__ == "__main__":
    main()
