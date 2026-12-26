#!/usr/bin/env python3
"""Fix Bengali name detection precision issues in the detector."""

import sys
import os
import re
import importlib.util

# Load the original detector
spec = importlib.util.spec_from_file_location("redact_text", "/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/medical_snapshots/redact_text.candidate_dea4fa66.py")
redact_text_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(redact_text_module)

# Get the original functions
detect_spans = redact_text_module.detect_spans

def analyze_leaks():
    """Analyze the specific leak patterns."""
    print("Analyzing Bengali name detection precision issues...")
    
    # Test cases that show the precision issues
    test_cases = [
        # Location over-detection issues
        ("এলাকা নতুন বারুইপাড়া।", {"LOC": [6, 21]}, {"LOC": [0, 21]}),
        ("বাজার পাঁচকুড়ি।", {"LOC": [6, 15]}, {"LOC": [0, 15]}),
        
        # Facility over-detection issues  
        ("ড. সামন্ত এর চেম্বার আশা জ্যোতি পলিক্লিনিক এ।", {"FAC": [21, 42]}, {"FAC": [13, 42]}),
        ("ডক্টর হাজরা এর চেম্বার অপূর্ব চেম্বার ক্লিনিক এ।", {"FAC": [23, 45]}, {"FAC": [15, 45]}),
        
        # Name over-detection issues
        ("রেখা এর আইডি টিকিট নং ৪৪৫৫।", {"NAME_P": [0, 4]}, {"NAME_P": [0, 7]}),
        
        # ID over-detection issues
        ("রেজিস্ট্রেশন নম্বর UHID2019456 ফর্মে লিখুন।", {"ID": [19, 30]}, {"ID": [0, 30]}),
    ]
    
    for text, expected, detected in test_cases:
        print(f"\nText: {text}")
        print(f"Expected: {expected}")
        print(f"Detected: {detected}")
        print(f"Issue: Over-detection by {detected[list(detected.keys())[0]][1] - expected[list(expected.keys())[0]][1]} chars")

def create_fixed_detector():
    """Create a fixed version of the detector with better precision."""
    
    # The key issues to fix:
    # 1. Location spans should not include location cue words like "এলাকা", "বাজার"
    # 2. Facility spans should not include facility cue words like "চেম্বার"  
    # 3. Name spans should be more precise and not extend into surrounding text
    # 4. ID spans should not include the keyword
    
    print("\nCreating fixed detector with improved precision...")
    
    # We'll create a wrapper function that post-processes the spans to fix precision issues
    def fixed_detect_spans(text):
        """Fixed version with better precision for Bengali name detection."""
        
        # Get the original spans
        original_spans = detect_spans(text)
        
        # Post-process to fix precision issues
        fixed_spans = []
        
        # Track overlapping spans to resolve conflicts
        spans_by_category = {"NAME_P": [], "NAME_D": [], "FAC": [], "LOC": [], "ID": [], "OTHER": []}
        
        # Group spans by category
        for span in original_spans:
            spans_by_category[span["category"]].append(span)
        
        # Fix location precision - exclude location cue words
        for span in spans_by_category["LOC"]:
            text_span = text[span["start"]:span["end"]]
            # Check if span starts with location cue words
            location_cues = ["এলাকা", "বাজার", "থানা", "গ্রাম", "জেলা", "নগর", "পাড়া", "বাসস্ট্যান্ড"]
            if any(text_span.startswith(cue) for cue in location_cues):
                # Adjust span to exclude the cue word
                # Find the first space after the cue
                first_space = text_span.find(" ")
                if first_space > 0:
                    adjusted_start = span["start"] + first_space + 1
                    if adjusted_start < span["end"]:
                        fixed_spans.append({
                            "start": adjusted_start,
                            "end": span["end"],
                            "category": "LOC"
                        })
                        continue
            fixed_spans.append(span)
        
        # Fix facility precision - exclude facility cue words
        for span in spans_by_category["FAC"]:
            text_span = text[span["start"]:span["end"]]
            # Check if span contains facility cue words like "চেম্বার"
            facility_cues = ["চেম্বার", "রুম", "ওয়ার্ড", "বেড"]
            for cue in facility_cues:
                if cue in text_span:
                    # Adjust span to exclude the cue word
                    cue_pos = text_span.find(cue)
                    if cue_pos > 0:
                        adjusted_end = span["start"] + cue_pos
                        if adjusted_end > span["start"]:
                            # Create adjusted span
                            adjusted_span = {
                                "start": span["start"],
                                "end": adjusted_end,
                                "category": "FAC"
                            }
                            # Check if this adjusted span already exists
                            exists = False
                            for s in fixed_spans:
                                if (s["category"] == "FAC" and 
                                    s["start"] == adjusted_span["start"] and 
                                    s["end"] == adjusted_span["end"]):
                                    exists = True
                                    break
                            if not exists:
                                fixed_spans.append(adjusted_span)
                            continue
            # Add original if no adjustment made
            if not any(s["category"] == "FAC" and s["start"] == span["start"] and s["end"] == span["end"] for s in fixed_spans):
                fixed_spans.append(span)
        
        # Fix name precision - be more careful about extensions
        for span in spans_by_category["NAME_P"]:
            text_span = text[span["start"]:span["end"]]
            # Check if the name extends too far into surrounding text
            # Common Bengali name patterns to check
            name_patterns = [
                r"[\u0980-\u09FF]+\s+র\s+",  # Name + "র" (possessive)
                r"[\u0980-\u09FF]+\s+এর\s+",  # Name + "এর" (possessive)
                r"[\u0980-\u09FF]+\s+কে\s+",  # Name + "কে" (accusative)
            ]
            
            for pattern in name_patterns:
                match = re.search(pattern, text_span)
                if match:
                    # Adjust span to exclude the possessive/accusative part
                    adjusted_end = span["start"] + match.end()
                    if adjusted_end < span["end"]:
                        adjusted_span = {
                            "start": span["start"],
                            "end": adjusted_end,
                            "category": "NAME_P"
                        }
                        # Check if this adjusted span already exists
                        exists = False
                        for s in fixed_spans:
                            if (s["category"] == "NAME_P" and 
                                s["start"] == adjusted_span["start"] and 
                                s["end"] == adjusted_span["end"]):
                                exists = True
                                break
                        if not exists:
                            fixed_spans.append(adjusted_span)
                        continue
            
            # Add original if no adjustment made
            if not any(s["category"] == "NAME_P" and s["start"] == span["start"] and s["end"] == span["end"] for s in fixed_spans):
                fixed_spans.append(span)
        
        # Fix ID precision - exclude ID keywords
        for span in spans_by_category["ID"]:
            text_span = text[span["start"]:span["end"]]
            # Check if span includes ID keywords
            id_keywords = ["রেজিস্ট্রেশন", "নম্বর", "আইডি", "টিকিট", "কেস", "বিল"]
            if any(keyword in text_span for keyword in id_keywords):
                # Try to find the actual ID value
                # Look for patterns like "UHID2019456", "৪৪৫৫", etc.
                id_pattern = r'[A-Z0-9\u09E6-\u09EF]{6,}'
                match = re.search(id_pattern, text_span)
                if match:
                    adjusted_start = span["start"] + match.start()
                    adjusted_end = span["start"] + match.end()
                    if adjusted_start < adjusted_end:
                        adjusted_span = {
                            "start": adjusted_start,
                            "end": adjusted_end,
                            "category": "ID"
                        }
                        # Check if this adjusted span already exists
                        exists = False
                        for s in fixed_spans:
                            if (s["category"] == "ID" and 
                                s["start"] == adjusted_span["start"] and 
                                s["end"] == adjusted_span["end"]):
                                exists = True
                                break
                        if not exists:
                            fixed_spans.append(adjusted_span)
                        continue
            
            # Add original if no adjustment made
            if not any(s["category"] == "ID" and s["start"] == span["start"] and s["end"] == span["end"] for s in fixed_spans):
                fixed_spans.append(span)
        
        # Add remaining categories (NAME_D, OTHER, etc.) without modification
        for category in ["NAME_D", "OTHER"]:
            for span in spans_by_category[category]:
                if not any(s["category"] == category and s["start"] == span["start"] and s["end"] == span["end"] for s in fixed_spans):
                    fixed_spans.append(span)
        
        # Sort spans by start position
        fixed_spans.sort(key=lambda x: x["start"])
        
        return fixed_spans
    
    return fixed_detect_spans

def test_fixed_detector():
    """Test the fixed detector on problematic cases."""
    print("\nTesting fixed detector...")
    
    fixed_detect_spans = create_fixed_detector()
    
    # Test cases that should be fixed
    test_cases = [
        ("এলাকা নতুন বারুইপাড়া।", {"LOC": [6, 21]}),
        ("বাজার পাঁচকুড়ি।", {"LOC": [6, 15]}),
        ("ড. সামন্ত এর চেম্বার আশা জ্যোতি পলিক্লিনিক এ।", {"FAC": [21, 42]}),
        ("ডক্টর হাজরা এর চেম্বার অপূর্ব চেম্বার ক্লিনিক এ।", {"FAC": [23, 45]}),
        ("রেখা এর আইডি টিকিট নং ৪৪৫৫।", {"NAME_P": [0, 4]}),
        ("রেজিস্ট্রেশন নম্বর UHID2019456 ফর্মে লিখুন।", {"ID": [19, 30]}),
    ]
    
    for text, expected in test_cases:
        detected = fixed_detect_spans(text)
        print(f"\nText: {text}")
        print(f"Expected: {expected}")
        print(f"Detected: {detected}")
        
        # Check if the fix worked
        success = True
        for exp_cat, exp_span in expected.items():
            found = False
            for det_span in detected:
                if (det_span["category"] == exp_cat and 
                    det_span["start"] == exp_span[0] and 
                    det_span["end"] == exp_span[1]):
                    found = True
                    break
            if not found:
                success = False
                print(f"❌ Missing expected {exp_cat} span {exp_span}")
        
        if success:
            print("✅ Fix successful!")
        else:
            print("❌ Fix failed")

if __name__ == "__main__":
    analyze_leaks()
    test_fixed_detector()