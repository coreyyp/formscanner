import sys, os
sys.path.append(r"c:\Users\smc_guest\Documents\Program")
import form_mapper
import form_submitter

sample_record = {
    "id": "FORM_TEST_FULL_93",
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
print(f"Sending Live Full Payload ({len(payload)} fields) to Google Form...")
success = form_submitter.submit_google_form(payload)
print("Live Submission Result:", "SUCCESS (HTTP 200/302)" if success else "FAILED")
