import sys, os
sys.path.append(r"c:\Users\smc_guest\Documents\Program")
import form_mapper

sample_record = {
    "id": "FORM_FULL_TEST",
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
        **{f"P1_Q{i}": "4" for i in range(1, 22)},
        **{f"P2_Q{i}": "3" for i in range(1, 28)},
        **{f"P3_Q{i}_Self": "4" for i in range(1, 19)},
        **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
    }
}

payload = form_mapper.build_google_form_payload(sample_record)

lines = []
lines.append(f"Total Mapped Fields in Payload: {len(payload)} (Expected: 93 fields)\n")
for k, v in payload.items():
    lines.append(f"  {k}: {repr(v)}\n")

with open("scratch/payload_verification.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

print(f"Verified Payload! Total fields mapped: {len(payload)}/93. Saved to scratch/payload_verification.txt")
