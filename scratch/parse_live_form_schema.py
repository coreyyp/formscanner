import json

with open("scratch/live_fb_public_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Structure of data: data[1][1] contains question items
items = data[1][1]
lines = []
lines.append(f"Total Question Items in Live Form: {len(items)}\n")

for idx, item in enumerate(items):
    title = item[1]
    item_type = item[3]
    question_data = item[4]
    
    lines.append(f"\n--- Item {idx+1}: {title} (Type: {item_type}) ---")
    if question_data:
        for q in question_data:
            q_id = q[0]
            options = q[1]
            options_str = [opt[0] for opt in options] if options else "Text/No options"
            lines.append(f"  Entry ID: entry.{q_id} | Options: {options_str}")
            
            # Check if this is a grid question (has sub-questions)
            if len(q) > 3 and q[3]:
                sub_qs = q[3]
                lines.append(f"  Grid Sub-questions ({len(sub_qs)}):")
                for sub in sub_qs:
                    lines.append(f"    Sub-ID: {sub[0]} | Title: {sub[1]}")

with open("scratch/live_schema_parsed.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

print("Saved parsed live schema to scratch/live_schema_parsed.txt")
