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

res = urllib.request.urlopen(req)
html = res.read().decode('utf-8')

match = re.search(r'FB_PUBLIC_LOAD_DATA_\s*=\s*(.*?);</script>', html)
data = json.loads(match.group(1))

items = data[1][1]
detailed_mapping = []

print("=== DETAILED GOOGLE FORM FIELD MAPPING ===")

for idx, item in enumerate(items):
    if not item or len(item) < 2 or not item[1]:
        continue
    
    title = item[1]
    item_type = item[3] if len(item) > 3 else None
    entries = item[4] if len(item) > 4 else []
    
    if not entries:
        continue
        
    print(f"\n--- Item {idx+1}: {title[:60]} (Type {item_type}) ---")
    
    for sub_idx, entry in enumerate(entries):
        entry_id = entry[0]
        sub_title = entry[3] if len(entry) > 3 and entry[3] else title
        options = [opt[0] for opt in entry[1]] if len(entry) > 1 and entry[1] else []
        
        detailed_mapping.append({
            "item_index": idx + 1,
            "title": title,
            "sub_title": sub_title,
            "entry_id": f"entry.{entry_id}",
            "options": options
        })
        
        print(f"  Sub {sub_idx+1}: {str(sub_title)[:50]} -> entry.{entry_id} (Options: {options[:5]})")

with open("detailed_form_mapping.json", "w", encoding="utf-8") as f:
    json.dump(detailed_mapping, f, ensure_ascii=False, indent=2)

print(f"\nSaved {len(detailed_mapping)} entry mappings to detailed_form_mapping.json")
