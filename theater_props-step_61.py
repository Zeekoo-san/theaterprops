# === Stage 61: Тесты импорта и экспорта ===
# Project: TheaterProps
import csv
import io
import json

def export_to_json(data, filename="theater_props.json"):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def import_from_json(filename="theater_props.json"):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)

def export_to_csv(data, filename="theater_props.csv"):
    rows = []
    for item in data:
        rows.append({
            "name": item.get("name"),
            "category": item.get("category"),
            "storage": item.get("storage"),
            "condition": item.get("condition"),
        })
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "category", "storage", "condition"])
        writer.writeheader()
        writer.writerows(rows)

def import_from_csv(filename="theater_props.csv"):
    data = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append({
                "name": row["name"],
                "category": row["category"],
                "storage": row["storage"],
                "condition": row["condition"],
            })
    return data

def export_to_json_string(data):
    return json.dumps(data, ensure_ascii=False, indent=2)

def import_from_json_string(json_string):
    return json.loads(json_string)

def export_to_csv_string(data):
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=["name", "category", "storage", "condition"])
    writer.writeheader()
    writer.writerows(data)
    return buffer.getvalue()

def import_from_csv_string(csv_string):
    buffer = io.StringIO(csv_string)
    reader = csv.DictReader(buffer)
    return [
        {
            "name": row["name"],
            "category": row["category"],
            "storage": row["storage"],
            "condition": row["condition"],
        }
        for row in reader
    ]
