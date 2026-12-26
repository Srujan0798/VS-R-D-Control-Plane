#!/usr/bin/env python3
"""
Run qwen2.5vl:7b on masked prescription images via local Ollama.
G-PHI CLOSED: All local; no PHI leaves this Mac.
"""

import json
import subprocess
import base64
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

CLINICAL_PROMPT = """You are a clinical documentation specialist. Extract structured clinical data from this masked prescription image.

The image has patient PII (name, gender, address, phone) already masked in black. Extract ONLY the clinical content.

Return STRICT JSON with this exact schema:
{
  "patient_pii": {
    "name": "[MASKED]",
    "gender": "[MASKED]", 
    "age": "[MASKED]",
    "address": "[MASKED]",
    "phone": "[MASKED]",
    "patient_id": "[MASKED]"
  },
  "complaints": ["complaint 1", "complaint 2"],
  "vitals": {
    "blood_pressure": "120/80",
    "pulse": "72",
    "temperature": "98.6",
    "spo2": "99"
  },
  "diagnosis": ["diagnosis 1", "diagnosis 2"],
  "investigations": ["test 1", "test 2"],
  "rx": [
    {"drug": "drug name", "dose": "500mg", "frequency": "BD", "duration": "5 days", "route": "oral"}
  ],
  "doctor": {
    "name": "[MASKED]",
    "signature_present": true
  },
  "next_visit": "date or empty",
  "notes": "any additional clinical notes"
}

Rules:
- Only include fields that are VISIBLY PRESENT in the image
- Use empty arrays/objects for missing sections
- NEVER invent clinical data not in the image
- Patient PII fields MUST be "[MASKED]" (already masked in image)
- Drug names, doses, frequencies must match exactly what's written
- If handwriting is illegible, note "illegible" in that field
"""

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def run_ollama_vlm(image_path, prompt):
    """Run qwen2.5vl:7b via Ollama CLI with image."""
    import base64
    b64 = encode_image(image_path)
    
    payload = {
        "model": "qwen2.5vl:7b",
        "prompt": prompt,
        "images": [b64],
        "stream": False,
        "options": {
            "temperature": 0.1,
            "num_ctx": 8192
        }
    }
    
    result = subprocess.run(
        ["ollama", "run", "qwen2.5vl:7b"],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        timeout=300
    )
    
    if result.returncode != 0:
        raise RuntimeError(f"Ollama failed: {result.stderr}")
    
    # Parse JSON from output
    try:
        # Find JSON in output
        output = result.stdout.strip()
        # Try to find JSON object
        start = output.find('{')
        end = output.rfind('}') + 1
        if start >= 0 and end > start:
            return json.loads(output[start:end])
        else:
            raise ValueError("No JSON found in output")
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse JSON: {e}\nOutput: {result.stdout[:500]}")

def main():
    print("Running qwen2.5vl:7b on masked prescriptions...")
    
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
        try:
            clinical_json = run_ollama_vlm(img_path, CLINICAL_PROMPT)
            
            # Save JSON
            json_path = JSON_DIR / f"{img_name.replace('.jpg', '.json')}"
            json_path.write_text(json.dumps(clinical_json, indent=2))
            print(f"  Saved: {json_path}")
            
        except Exception as e:
            print(f"  ERROR: {e}")
            # Write error placeholder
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