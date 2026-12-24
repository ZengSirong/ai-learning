import json

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

active = [item for item in data if item.get("active") == True]

with open("active.json", "w", encoding="utf-8") as f:
    json.dump(active, f, ensure_ascii=False, indent=2)

print(f"过滤完成：{len(data)} 条 -> {len(active)} 条")
