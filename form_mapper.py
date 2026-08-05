import json
import os

MAPPING_FILE = os.path.join(os.path.dirname(__file__), "detailed_form_mapping.json")

def load_field_mappings():
    if not os.path.exists(MAPPING_FILE):
        return {}
        
    with open(MAPPING_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    mappings = {}
    
    # 1. Consent Checkbox (Index 0)
    mappings["consent"] = data[0]["entry_id"]

    # 2. Part 1: Q1 to Q21 (Index 1 to 21)
    for i in range(21):
        mappings[f"P1_Q{i+1}"] = data[1 + i]["entry_id"]

    # 3. Part 2: Q1 to Q27 (Index 22 to 48)
    for i in range(27):
        mappings[f"P2_Q{i+1}"] = data[22 + i]["entry_id"]

    # 4. Part 3 Self: Q1 to Q18 (Index 49 to 66)
    for i in range(18):
        mappings[f"P3_Q{i+1}_Self"] = data[49 + i]["entry_id"]

    # 5. Part 3 Others: Q1 to Q18 (Index 67 to 84)
    for i in range(18):
        mappings[f"P3_Q{i+1}_Others"] = data[67 + i]["entry_id"]

    # 6. Part 4 Demographics (Index 85 to 92)
    mappings["gender"] = data[85]["entry_id"]
    mappings["age"] = data[86]["entry_id"]
    mappings["tenure"] = data[87]["entry_id"]
    mappings["marital_status"] = data[88]["entry_id"]
    mappings["children"] = data[89]["entry_id"]
    mappings["education"] = data[90]["entry_id"]
    mappings["position"] = data[91]["entry_id"]
    mappings["department"] = data[92]["entry_id"]

    return mappings

FIELD_ENTRY_MAP = load_field_mappings()

def build_google_form_payload(record):
    """
    Transforms internal survey record dict into exact Google Form HTTP POST payload.
    Omits blank/empty values.
    """
    payload = {}
    
    # Consent checkbox
    if record.get("consent_checked", True):
        payload[FIELD_ENTRY_MAP["consent"]] = "รับทราบและยินยอม"

    # Demographics
    demo = record.get("demographics", {})
    for demo_key in ["gender", "age", "tenure", "marital_status", "children", "education", "position", "department"]:
        val = demo.get(demo_key)
        if val and str(val).strip() and demo_key in FIELD_ENTRY_MAP:
            payload[FIELD_ENTRY_MAP[demo_key]] = str(val).strip()

    # Answers (Part 1, Part 2, Part 3)
    answers = record.get("answers", {})
    for q_key, val in answers.items():
        if val and str(val).strip() and q_key in FIELD_ENTRY_MAP:
            payload[FIELD_ENTRY_MAP[q_key]] = str(val).strip()

    return payload
