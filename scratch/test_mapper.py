import sys, os
sys.path.append(r"c:\Users\smc_guest\Documents\Program")
import form_mapper

record = {
    "id": "FORM_TEST",
    "consent_checked": True,
    "demographics": {
        "gender": "ชาย",
        "age": "35",
        "tenure": "8",
        "marital_status": "สมรส",
        "children": "2",
        "education": "ปริญญาตรี",
        "position": "พนักงาน",
        "department": "SWI Biogas"
    },
    "answers": {
        "P1_Q1": "4",
        "P1_Q2": "4",
        "P2_Q1": "3",
        "P3_Q1_Self": "4",
        "P3_Q1_Others": "4"
    }
}

payload = form_mapper.build_google_form_payload(record)
print("Generated Payload Total Fields:", len(payload))
for k, v in list(payload.items())[:10]:
    print(f"  {k}: {repr(v)}")
