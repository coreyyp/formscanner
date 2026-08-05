import sys, os
sys.path.append(r"c:\Users\smc_guest\Documents\Program")
import requests
import re
import form_mapper

url_view = "https://docs.google.com/forms/d/e/1FAIpQLScOgVh0mJhDDvcEpwKb_DXkvxTfhS5uZ_Ehr-X3_r7hIMHQKA/viewform"
url_submit = "https://docs.google.com/forms/d/e/1FAIpQLScOgVh0mJhDDvcEpwKb_DXkvxTfhS5uZ_Ehr-X3_r7hIMHQKA/formResponse"

session = requests.Session()
resp_get = session.get(url_view)
html = resp_get.text

fbzx_match = re.search(r'name="fbzx"\s+value="(-?\d+)"', html)
fbzx_token = fbzx_match.group(1) if fbzx_match else ""
print(f"Fetched live fbzx token: {fbzx_token}")

sample_record = {
    "id": "FORM_TEST_MULTIPAGE",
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

payload["pageHistory"] = "0,1,2,3"
payload["fbzx"] = fbzx_token

print(f"Sending Multi-Page Payload ({len(payload)} parameters, pageHistory=0,1,2,3)...")

headers = {
    "Content-Type": "application/x-www-form-urlencoded",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

resp_post = session.post(url_submit, data=payload, headers=headers)
print("POST Response Status Code:", resp_post.status_code)
if "your response has been recorded" in resp_post.text.lower() or "ได้บันทึกคำตอบของคุณไว้แล้ว" in resp_post.text:
    print("SUCCESS: Google Form confirmed response recorded across all pages!")
else:
    print("Response text snippet:", resp_post.text[:300])
