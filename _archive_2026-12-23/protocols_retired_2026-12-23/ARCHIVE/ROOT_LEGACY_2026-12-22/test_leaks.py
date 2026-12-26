#!/usr/bin/env python3
"""Test the current detector on l2_v5 and l2_holdout_v3 to understand leaks."""

import sys
import os
import json
import re

# Add the detector path
sys.path.append('/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/medical_snapshots')

# Import the detector
import importlib.util
spec = importlib.util.spec_from_file_location("redact_text", "/Users/srujansai/Desktop/VS R&D CP/02_memory/sources/medical_snapshots/redact_text.candidate_dea4fa66.py")
redact_text_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(redact_text_module)

# Get the functions we need
detect_spans = redact_text_module.detect_spans
redact_text = redact_text_module.redact_text

def test_on_set(lines_jsonl_path):
    """Test detector on a test set and return results."""
    results = []
    leaks = []
    
    with open(lines_jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            data = json.loads(line.strip())
            text = data['text']
            expected_spans = data['spans']
            
            # Run the detector
            detected_spans = detect_spans(text)
            
            # Compare with expected
            detected_categories = set()
            expected_categories = set()
            
            for span in detected_spans:
                detected_categories.add(span['category'])
            
            for span in expected_spans:
                expected_categories.add(span['category'])
            
            # Check for leaks (expected spans not detected)
            for span in expected_spans:
                found = False
                for d_span in detected_spans:
                    if (d_span['category'] == span['category'] and 
                        d_span['start'] == span['start'] and 
                        d_span['end'] == span['end']):
                        found = True
                        break
                
                if not found:
                    leaks.append({
                        'text': text,
                        'expected': span,
                        'detected': detected_spans
                    })
            
            results.append({
                'text': text,
                'expected': expected_spans,
                'detected': detected_spans,
                'detected_categories': detected_categories,
                'expected_categories': expected_categories
            })
    
    return results, leaks

def main():
    # Test l2_v5
    print("Testing on l2_v5...")
    l2_v5_results, l2_v5_leaks = test_on_set('/Users/srujansai/Desktop/Med Dataset/work/synth/l2_v5/lines.jsonl')
    print(f"l2_v5 leaks: {len(l2_v5_leaks)}")
    
    # Test l2_holdout_v3
    print("Testing on l2_holdout_v3...")
    l2_holdout_results, l2_holdout_leaks = test_on_set('/Users/srujansai/Desktop/Med Dataset/work/synth/l2_holdout_v3/lines.jsonl')
    print(f"l2_holdout_v3 leaks: {len(l2_holdout_leaks)}")
    
    # Analyze leaks
    print("\nAnalyzing l2_v5 leaks:")
    for i, leak in enumerate(l2_v5_leaks[:5]):  # Show first 5 leaks
        print(f"\nLeak {i+1}:")
        print(f"Text: {leak['text']}")
        print(f"Expected: {leak['expected']}")
        print(f"Detected: {leak['detected']}")
    
    print("\nAnalyzing l2_holdout_v3 leaks:")
    for i, leak in enumerate(l2_holdout_leaks[:5]):  # Show first 5 leaks
        print(f"\nLeak {i+1}:")
        print(f"Text: {leak['text']}")
        print(f"Expected: {leak['expected']}")
        print(f"Detected: {leak['detected']}")

if __name__ == "__main__":
    main()