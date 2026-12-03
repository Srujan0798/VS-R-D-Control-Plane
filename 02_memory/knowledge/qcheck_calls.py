import datetime
import json
import re
import sys
import unicodedata


def norm(value):
    value = unicodedata.normalize("NFKC", value)
    value = re.sub(r"[‘’]", "'", value)
    value = re.sub(r"[“”]", '"', value)
    return re.sub(r"\s+", " ", value).strip().lower()


reports = []
for call_id in sys.argv[1:]:
    source = f"calls/{call_id}.json"
    transcript = f"inputs/calls_ts/{call_id}.ts.txt"
    with open(source, encoding="utf-8") as handle:
        data = json.load(handle)
    with open(transcript, encoding="utf-8") as handle:
        transcript_text = re.sub(r"\[\d{2}:\d{2}(?:\.\d+)?\]\s*", "", handle.read())
        source_text = norm(transcript_text)

    kept = 0
    dropped = []
    for field, value in data.items():
        if not isinstance(value, list):
            continue
        checked_items = []
        for index, item in enumerate(value):
            if not isinstance(item, dict):
                checked_items.append(item)
                continue
            quote = item.get("quote", "")
            timestamp = item.get("ts", "")
            serial = json.dumps(item, ensure_ascii=False)
            phone = re.search(r"(?<!\d)(?:\+91[\s-]*)?(?:0[\s-]*)?[6-9](?:[\s-]*\d){9}(?!\d)", serial)
            credential = re.search(r"(?i)(?:\b(?:password|passwd|pwd|api[_\s-]*key|secret)\b\s*[:=]\s*\S+|\b(?:otp|one[-\s]*time\s+(?:password|code)|authenticator\s+code)\b\s*(?:is\s*[:=]?|[:=])?\s*\d{4,8}\b|\b(?:bank\s+)?account\s+(?:number|no)\.?\s*(?:is\s*[:=]?|[:=])?\s*\d{6,18}\b)", serial)
            reason = None
            if phone:
                reason = "PHONE"
            elif credential:
                reason = "CREDENTIAL"
            elif not timestamp or not quote or norm(quote) not in source_text:
                reason = "QUOTE"
            if reason:
                dropped.append({"list": field, "index": index, "reason": reason, "ts": timestamp, "quote": quote})
            else:
                checked_items.append(item)
                kept += 1
        data[field] = checked_items

    checked_path = f"calls/{call_id}.checked.json"
    with open(checked_path, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    reports.append({"call_id": call_id, "checked_file": checked_path, "items_kept": kept, "items_dropped": len(dropped), "drops": dropped})
    print(f"{call_id}: quote OK {kept} / {kept + len(dropped)}")

with open("calls/CALLS_QUOTE_CHECK.json", "w", encoding="utf-8") as handle:
    json.dump({"generated_at": datetime.datetime.now().astimezone().isoformat(), "calls": reports}, handle, ensure_ascii=False, indent=2)
    handle.write("\n")
