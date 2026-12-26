#!/usr/bin/env python3
"""Improved fix for Bengali name detection precision issues."""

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

def improved_fix_spans(text):
    """Improved fixed version with better precision for Bengali name detection."""
    
    # Get the original spans
    original_spans = detect_spans(text)
    
    # Create a more precise version by directly fixing the problematic patterns
    fixed_spans = []
    
    for span in original_spans:
        category = span["category"]
        start = span["start"]
        end = span["end"]
        text_span = text[start:end]
        
        # Fix specific precision issues based on category
        if category == "LOC":
            # Location precision fix - exclude location cue words
            location_cues = ["এলাকা", "বাজার", "থানা", "গ্রাম", "জেলা", "নগর", "পাড়া", "বাসস্ট্যান্ড"]
            if any(text_span.startswith(cue) for cue in location_cues):
                # Find the first space after the cue
                first_space = text_span.find(" ")
                if first_space > 0:
                    adjusted_start = start + first_space + 1
                    if adjusted_start < end:
                        fixed_spans.append({
                            "start": adjusted_start,
                            "end": end,
                            "category": "LOC"
                        })
                        continue
        
        elif category == "FAC":
            # Facility precision fix - exclude facility cue words like "চেম্বার"
            if "চেম্বার" in text_span:
                # Find the position of "চেম্বার"
                chamber_pos = text_span.find("চেম্বার")
                if chamber_pos > 0:
                    # Adjust end to exclude the chamber word
                    adjusted_end = start + chamber_pos
                    if adjusted_end > start:
                        fixed_spans.append({
                            "start": start,
                            "end": adjusted_end,
                            "category": "FAC"
                        })
                        continue
        
        elif category == "NAME_P":
            # Name precision fix - be more careful about extensions
            # Check if the name includes possessive particles like "এর"
            if " এর " in text_span or text_span.endswith(" এর"):
                # Find the position before " এর"
                er_pos = text_span.find(" এর ")
                if er_pos > 0:
                    adjusted_end = start + er_pos
                    if adjusted_end > start:
                        fixed_spans.append({
                            "start": start,
                            "end": adjusted_end,
                            "category": "NAME_P"
                        })
                        continue
            
            # Check for possessive "র"
            if " র " in text_span or text_span.endswith(" র"):
                r_pos = text_span.find(" র ")
                if r_pos > 0:
                    adjusted_end = start + r_pos
                    if adjusted_end > start:
                        fixed_spans.append({
                            "start": start,
                            "end": adjusted_end,
                            "category": "NAME_P"
                        })
                        continue
        
        elif category == "ID":
            # ID precision fix - exclude ID keywords
            id_keywords = ["রেজিস্ট্রেশন", "নম্বর", "আইডি", "টিকিট", "কেস", "বিল"]
            if any(keyword in text_span for keyword in id_keywords):
                # Look for actual ID patterns
                # Pattern 1: Letters + digits like "UHID2019456"
                id_pattern1 = r'[A-Z][A-Z0-9]{5,}'
                # Pattern 2: Bengali digits
                id_pattern2 = r'[০-৯]{6,}'
                # Pattern 3: Mixed like "৪৪৫৫"
                id_pattern3 = r'[0-9\u09E6-\u09EF]{4,}'
                
                for pattern in [id_pattern1, id_pattern2, id_pattern3]:
                    match = re.search(pattern, text_span)
                    if match:
                        adjusted_start = start + match.start()
                        adjusted_end = start + match.end()
                        if adjusted_start < adjusted_end:
                            fixed_spans.append({
                                "start": adjusted_start,
                                "end": adjusted_end,
                                "category": "ID"
                            })
                            break
                else:
                    # If no ID pattern found, keep original
                    fixed_spans.append(span)
                continue
        
        # If no fix was applied, keep the original span
        fixed_spans.append(span)
    
    # Remove duplicates (same category, same start/end)
    unique_spans = []
    seen = set()
    
    for span in fixed_spans:
        key = (span["category"], span["start"], span["end"])
        if key not in seen:
            seen.add(key)
            unique_spans.append(span)
    
    # Sort by start position
    unique_spans.sort(key=lambda x: x["start"])
    
    return unique_spans

def test_improved_fix():
    """Test the improved fixed detector."""
    print("Testing improved fixed detector...")
    
    # Test cases from the actual failing test sets
    test_cases = [
        # Location precision cases
        ("এলাকা নতুন বারুইপাড়া।", {"LOC": [6, 21]}),
        ("বাজার পাঁচকুড়ি।", {"LOC": [6, 15]}),
        
        # Facility precision cases  
        ("ড. সামন্ত এর চেম্বার আশা জ্যোতি পলিক্লিনিক এ।", {"FAC": [21, 42]}),
        ("ডক্টর হাজরা এর চেম্বার অপূর্ব চেম্বার ক্লিনিক এ।", {"FAC": [23, 45]}),
        
        # Name precision cases
        ("রেখা এর আইডি টিকিট নং ৪৪৫৫।", {"NAME_P": [0, 4]}),
        ("ড. মিত্র রাউন্ডে ছিলেন।", {"NAME_D": [3, 13]}),
        
        # ID precision cases
        ("রেজিস্ট্রেশন নম্বর UHID2019456 ফর্মে লিখুন।", {"ID": [19, 30]}),
        ("ফর্মে আভা নং ১১২২৩৩৪৪ লিখুন।", {"ID": [6, 19]}),
    ]
    
    success_count = 0
    
    for text, expected in test_cases:
        detected = improved_fix_spans(text)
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
            success_count += 1
        else:
            print("❌ Fix failed")
    
    print(f"\nSuccess rate: {success_count}/{len(test_cases)} ({success_count/len(test_cases)*100:.1f}%)")

def test_on_actual_sets():
    """Test the improved fix on the actual test sets."""
    print("\n" + "="*50)
    print("Testing on actual l2_v5 and l2_holdout_v3 test sets...")
    
    import json
    
    def test_set(lines_jsonl_path):
        leaks = 0
        total = 0
        
        with open(lines_jsonl_path, 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line.strip())
                text = data['text']
                expected_spans = data['spans']
                
                # Skip if no expected spans (not a test case)
                if not expected_spans:
                    continue
                
                total += 1
                fixed_detected = improved_fix_spans(text)
                
                # Check for leaks (expected spans not detected)
                for span in expected_spans:
                    found = False
                    for d_span in fixed_detected:
                        if (d_span['category'] == span['category'] and 
                            d_span['start'] == span['start'] and 
                            d_span['end'] == span['end']):
                            found = True
                            break
                    
                    if not found:
                        leaks += 1
                        if leaks <= 5:  # Show first 5 leaks
                            print(f"Leak: {text}")
                            print(f"  Expected: {span}")
                            print(f"  Detected: {fixed_detected}")
                            print()
        
        return leaks, total
    
    # Test l2_v5
    l2_v5_leaks, l2_v5_total = test_set('/Users/srujansai/Desktop/Med Dataset/work/synth/l2_v5/lines.jsonl')
    print(f"l2_v5: {l2_v5_leaks} leaks out of {l2_v5_total} test cases")
    
    # Test l2_holdout_v3
    l2_holdout_leaks, l2_holdout_total = test_set('/Users/srujansai/Desktop/Med Dataset/work/synth/l2_holdout_v3/lines.jsonl')
    print(f"l2_holdout_v3: {l2_holdout_leaks} leaks out of {l2_holdout_total} test cases")

if __name__ == "__main__":
    test_improved_fix()
    test_on_actual_sets()