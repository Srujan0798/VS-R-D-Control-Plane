#!/usr/bin/env python3
"""
Run qwen2.5vl:7b on masked prescriptions via Ollama REST API (correct format).
"""

import json
import base64
import requests
from pathlib import Path

MASKED_DIR = Path("/Users/srujansai/Desktop/Med Dataset/work/vinay_prescriptions_2026-12-15_fixed/masked")
JSON_DIR = Path("/Users/srujansai/Desktop/Med Dataset/work/vinay_prescriptions_2026-12-15_fixed/clinical_json")
JSON_DIR.mkdir(exist_ok=True)

IMAGE_FILES = [
    "masked_IMG-20261215-WA0002.jpg",
    "masked_IMG-20261215-WA0003.jpg",
    "masked_IMG-20261215-WA0004.jpg",
    "masked_IMG-20261215-WA0005.jpg",
    "masked_IMG-20261215-WA0006.jpg"
]

CLINICAL_PROMPT = """Extract structured clinical data from this masked prescription image. PII is already masked in black.

Return ONLY valid JSON with this exact schema:
{
  "patient_pii": {"name": "[MASKED]", "gender": "[MASKED]", "age": "[MASKED]", "address": "[MASKED]", "phone": "[MASKED]", "patient_id": "[MASKED]"},
  "complaints": [],
  "vitals": {"blood_pressure": "", "pulse": "", "temperature": "", "spo2": ""},
  "diagnosis": [],
  "investigations": [],
  "rx": [{"drug": "", "dose": "", "frequency": "", "duration": "", "route": ""}],
  "doctor": {"name": "[MASKED]", "signature_present": false},
  "next_visit": "",
  "notes": ""
}

Rules: Only include VISIBLE fields. Use empty strings/arrays for missing. No markdown, no explanations, ONLY JSON."""

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def main():
    print("Running qwen2.5vl:7b via Ollama REST API (correct format)...")
    OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
    
    for img_name in ["masked_IMG-20261215-WA0002.jpg",
                     "masked_IMG-20261215-WA0003.jpg",
                     "masked_IMG-20261215-WA0004.jpg",
                     "masked_IMG-20261215-WA0005.jpg",
                     "masked_IMG-20261215-WA0006.jpg"]:
        img_path = MASKED_DIR / img_name
        if not img_path.exists():
            print(f"Missing: {img_path}")
            continue
        
        print(f"Processing {img_name}...")
        b64 = encode_image(img_path)
        
        payload = {
            "model": "qwen2.5vl:7b",
            "prompt": CLINICAL_PROMPT,
            "images": [b64],
            "stream": False,
            "options": {"temperature": 0.1, "num_ctx": 8192}
        }
        
        try:
            response = requests.post(OLLAMA_URL, json=payload, timeout=300)
            if response.status_code != 200:
                raise RuntimeError(f"HTTP {response.status_code}: {response.text}")
            
            result = response.json()
            output = result.get("response", "").strip()
            
            # Extract JSON from response
            start = output.find('{')
            end = output.rfind('}') + 1
            if start >= 0 and end > start:
                clinical_json = json.loads(output[start:end])
            else:
                raise ValueError(f"No JSON found in: {output[:300]}")
            
            json_path = JSON_DIR / f"{img_name.replace('.jpg', '.json')}"
            json_path.write_text(json.dumps(clinical_json, indent=2))
            print(f"  Saved: {json_path}")
            
        except Exception as e:
            print(f"  ERROR: {e}")
            error_json = {
                "error": str(e),
                "patient_pii": {"name": "[MASKED]", "gender": "[MASKED]", "age": "[MASKED]", 
                               "address": "[MASKED]", "phone": "[MASKED]", "patient_id": "[MASKED]"},
                "complaints": [], "vitals": {}, "diagnosis": [], "investigations": [],
                "rx": [], "doctor": {"name": "[MASKED]", "signature_present": False}
            }
            json_path = JSON_DIR / f"{img_name.replace('.jpg', '.json')}"
            json_path.write_text(json.dumps(error_json, indent=2))

if __name__ == "__main__":
    main()