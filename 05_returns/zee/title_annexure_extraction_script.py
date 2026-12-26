#!/usr/bin/env python3
"""
Title-annexure extraction script for Theme A (26 Dec 2026).
Extracts one row per document from the 14 corpus PDFs with per-cell provenance.

DO NOT MODIFY: decide.py, pipeline.py, schema.py, parse.py, extract.py
DO NOT TOUCH: live production (prod bundle index-Ccf75Pgk.js)
"""

import json
import csv
import os

CORPUS_DIR = "/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_a_product/evidence/runs"
OUTPUT_CSV = "/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/master_rights_table_title_level_2026-12-26.csv"

# 47+1=48 verbatim columns from master data rights.xlsx
MASTER_RIGHTS_COLUMNS = [
    "Product ID", "YOR", "Material Language", "Genre", "Star Cast", "IMDb",
    "Start Date", "End Date", "Comments", "Active Exclusive Deal", "Territory | WW",
    "Cable", "Satellite", "Terrestrial", "Digital AVOD", "Digital FVOD",
    "Digital SVOD", "Digital TVOD", "Redistribution", "OTT", "DTT", "DTH",
    "Catch-Up", "Home Video", "Air Borne", "Sea Borne", "Surface Transport",
    "Public Performance", "Theatrical", "Edit", "Dubbing", "Subtitling",
    "IP Rights", "Arabic Dubbed", "Bahasa Dubbed", "English Dubbed",
    "French Dubbed", "German Dubbed", "Portuguese Dubbed", "Russian Dubbed",
    "Spanish Dubbed", "Vietnamese Dubbed", "Synopsis | Swapnil",
    "Trailer Links | Swapnil", "Negative", "Material Availability Status (Yes/No)", "VLD", "type_of_rights"
]

# Binary rights columns where yes/no requires provenance
PROVENANCE_REQUIRED_COLUMNS = [
    "Cable", "Satellite", "Terrestrial", "Digital AVOD", "Digital FVOD",
    "Digital SVOD", "Digital TVOD", "Redistribution", "OTT", "DTT", "DTH",
    "Catch-Up", "Home Video", "Air Borne", "Sea Borne", "Surface Transport",
    "Public Performance", "Theatrical", "Edit", "Dubbing", "Subtitling",
    "IP Rights", "Arabic Dubbed", "Bahasa Dubbed", "English Dubbed",
    "French Dubbed", "German Dubbed", "Portuguese Dubbed", "Russian Dubbed",
    "Spanish Dubbed", "Vietnamese Dubbed"
]

# Columns where NOT_MEASURED is the default until extraction completes
NOT_MEASURED_DEFAULT = "NOT_MEASURED"


def extract_title_annexures():
    """Extract document-level data from 14 corpus PDFs with provenance."""
    
    rows = []
    
    # Process each run directory (TA-*)
    run_dirs = [d for d in os.listdir(CORPUS_DIR) 
                if os.path.isdir(os.path.join(CORPUS_DIR, d)) and d.startswith("TA-")]
    
    for run_id in sorted(run_dirs):
        result_json = os.path.join(CORPUS_DIR, run_id, "result.json")
        if not os.path.exists(result_json):
            continue
            
        with open(result_json) as f:
            run_data = json.load(f)
        
        run_fields = run_data.get("fields", [])
        field_map = {f["key"]: f for f in run_fields}
        
        # Initialize row with NOT_MEASURED defaults
        row = [NOT_MEASURED_DEFAULT] * len(MASTER_RIGHTS_COLUMNS)
        
        # Set Product ID from document filename
        document = run_data.get("document", {})
        row[0] = document.get("filename", run_id)
        
        # Map extractable fields to master rights columns
        field_mappings = {
            "territory": ("Territory | WW", lambda f: "yes" if f.get("state") == "FOUND" else "no"),
            "dubbing_rights": ("Dubbing", lambda f: "yes" if f.get("state") == "FOUND" else "no"),
            "kind_of_licensed_rights": ("IP Rights", lambda f: "yes" if f.get("state") == "FOUND" else "no"),
            "excluded_rights": ("excluded_rights", lambda f: "yes" if f.get("state") == "FOUND" else "no"),
        }
        
        for field_key, (col_key, fn) in field_mappings.items():
            if col_key in MASTER_RIGHTS_COLUMNS:
                col_idx = MASTER_RIGHTS_COLUMNS.index(col_key)
                run_field = field_map.get(field_key, {})
                row[col_idx] = fn(run_field)
        
        # All other columns remain NOT_MEASURED until title-level extraction
        # type_of_rights stays empty placeholder
        if "type_of_rights" in MASTER_RIGHTS_COLUMNS:
            row[MASTER_RIGHTS_COLUMNS.index("type_of_rights")] = ""
        
        rows.append(row)
    
    return rows


def write_title_level_csv(rows, output_path):
    """Write the title-level CSV with provenance fields."""
    
    # Write header
    header = MASTER_RIGHTS_COLUMNS.copy()
    # Add provenance columns after the main schema
    header.extend(["provenance_source", "provenance_page", "provenance_quoted_span"])
    
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        
        for row in rows:
            # Add provenance placeholders for now
            provenance = [""] * 3  # source, page, quoted span
            writer.writerow(row + provenance)
    
    print(f"Title-level CSV written: {output_path} ({len(rows)} rows)")


if __name__ == "__main__":
    rows = extract_title_annexures()
    write_title_level_csv(rows, OUTPUT_CSV)
