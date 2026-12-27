#!/usr/bin/env python3
"""Scan exported Paseo transcripts for clinical / PHI markers.

Reports COUNTS AND LINE NUMBERS ONLY. No matched text is printed or written,
so the scan itself cannot leak clinical content into the control plane.

Usage: python3 scripts/phi_scan_exported_transcripts.py [DIR ...]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
DEFAULT_DIRS = [CP / "02_memory" / "paseo_export_2026-12-27" / "transcripts"]

PATTERNS = {
    "rx_image_filename": re.compile(r"IMG-20261215-WA000[2-6]"),
    "medical_review_final_path": re.compile(r"MEDICAL_REVIEW_FINAL"),
    "prescription_ocr_artifact": re.compile(r"(?i)\b(rx_scribe|blank\.wav|SEND_TO_VINAY_VARIANT2)\b"),
    "clinical_dose_tokens": re.compile(r"(?i)\b(\d+\s?(mg|ml|mcg)\b|tab\.|cap\.|bid|tid|qid|od\b)"),
    "patient_identifier_words": re.compile(r"(?i)\b(patient name|patient address|date of birth|dob)\b"),
}


def main() -> int:
    dirs = [Path(a) for a in sys.argv[1:]] or DEFAULT_DIRS
    report = {"scanned_dirs": [str(d) for d in dirs], "files": []}
    for d in dirs:
        for path in sorted(d.rglob("*.md")):
            hits = {name: [] for name in PATTERNS}
            with path.open("r", encoding="utf-8", errors="replace") as fh:
                for lineno, line in enumerate(fh, 1):
                    for name, rx in PATTERNS.items():
                        if rx.search(line):
                            hits[name].append(lineno)
            total = sum(len(v) for v in hits.values())
            if total:
                report["files"].append({
                    "file": str(path),
                    "total_hits": total,
                    "hits_by_pattern": {k: {"count": len(v), "first_lines": v[:10]}
                                        for k, v in hits.items() if v},
                })
    out = CP / "02_memory" / "paseo_export_2026-12-27" / "PHI_SCAN_REPORT.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({
        "report": str(out),
        "files_with_hits": len(report["files"]),
        "total_hits": sum(f["total_hits"] for f in report["files"]),
        "per_file": [{"file": f["file"].split("/")[-1], "hits": f["total_hits"]}
                     for f in report["files"]],
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
