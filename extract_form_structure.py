import urllib.request
import re
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

FORM_URL = "https://forms.gle/PoGfa594QpC6uaBJ8"

req = urllib.request.Request(
    FORM_URL,
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
)

print("Fetching Google Form HTML...")
res = urllib.request.urlopen(req)
html = res.read().decode('utf-8')

# Google Form embeds data in FB_PUBLIC_LOAD_DATA_ variable
match = re.search(r'FB_PUBLIC_LOAD_DATA_\s*=\s*(.*?);</script>', html)
if not match:
    print("FB_PUBLIC_LOAD_DATA_ not found!")
    exit(1)

data = json.loads(match.group(1))

print(f"Form Title: {data[1][8]}")
items = data[1][1]
form_structure = []

print(f"\n--- Total Question Items: {len(items)} ---")
for idx, item in enumerate(items):
    if not item or len(item) < 2 or not item[1]:
        continue
    
    question_title = item[1]
    question_type = item[3] if len(item) > 3 else None
    
    # Extract entry ID
    entry_id = None
    options = []
    
    if len(item) > 4 and item[4]:
        entry_details = item[4][0]
        entry_id = entry_details[0]
        if len(entry_details) > 1 and entry_details[1]:
            options = [opt[0] for opt in entry_details[1] if opt]
            
    form_structure.append({
        "index": idx + 1,
        "title": question_title,
        "entry_id": f"entry.{entry_id}" if entry_id else None,
        "type": question_type,
        "options": options
    })
    
    print(f"[{idx+1}] {question_title[:60]} | entry.{entry_id} | Type: {question_type} | Options: {options[:5]}")

with open("form_mapping.json", "w", encoding="utf-8") as f:
    json.dump(form_structure, f, ensure_ascii=False, indent=2)

print("\nForm structure saved to form_mapping.json successfully.")
