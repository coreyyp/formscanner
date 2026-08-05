import json

with open("detailed_form_mapping.json", "r", encoding="utf-8") as f:
    data = json.load(f)

lines = []
lines.append(f"Total items in detailed_form_mapping.json: {len(data)}\n")

for i, item in enumerate(data):
    entry_id = item.get("entry_id")
    title = item.get("title", "")
    sub = item.get("sub_title", "")
    idx = item.get("item_index")
    options = item.get("options", [])
    
    sub_text = sub[0] if isinstance(sub, list) else sub
    lines.append(f"[{i+1}] idx={idx} entry={entry_id} options={options} title={sub_text[:40]}\n")

with open("scratch/mapping_summary.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

print("Saved mapping summary to scratch/mapping_summary.txt")
