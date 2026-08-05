import sys, os
sys.path.append(r"c:\Users\smc_guest\Documents\Program")
import form_mapper
import form_submitter

record = {
    "id": "FORM_TEST_LIVE",
    "consent_checked": True,
    "demographics": {
        "gender": "ชาย",
        "age": "30",
        "tenure": "5",
        "marital_status": "โสด",
        "children": "",
        "education": "ปริญญาตรี",
        "position": "พนักงาน",
        "department": "SWI Biogas"
    },
    "answers": {
        "P1_Q1": "5",
        "P1_Q2": "5",
        "P2_Q1": "4",
        "P3_Q1_Self": "4",
        "P3_Q1_Others": "4"
    }
}

payload = form_mapper.build_google_form_payload(record)
print("Sending Live HTTP POST payload to Google Form...")
success = form_submitter.submit_google_form(payload)
print("Live Submission Status:", "SUCCESS (HTTP 200/302)" if success else "FAILED")
