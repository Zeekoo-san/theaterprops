# === Stage 69: Вспомогательные функции ===
# Project: TheaterProps
def categorize_item(name, category, storage, status):
    return {"name": name, "category": category, "storage": storage, "status": status}


def item_key(item):
    return item["name"] + "/" + item["category"] + "/" + item["storage"]


def describe_item(item):
    return item["name"] + " (" + item["category"] + ", " + item["storage"] + ", " + item["status"] + ")"


def is_available(item):
    return item["status"] == "available"


def record_item_issue(item, borrower, scene, date):
    item["status"] = "issued"
    item["borrowed_by"] = borrower
    item["scene_id"] = scene
    item["issued_on"] = date


def record_item_return(item, date):
    item["status"] = "available"
    item["returned_on"] = date
    item.pop("borrowed_by", None)
    item.pop("scene_id", None)
    item.pop("issued_on", None)


def count_by_category(items):
    counts = {}
    for item in items:
        counts[item["category"]] = counts.get(item["category"], 0) + 1
    return counts


def find_item(items, name):
    for item in items:
        if item["name"] == name:
            return item
    return None


def format_inventory(items):
    lines = []
    for item in items:
        lines.append("  - " + describe_item(item))
    return "\n".join(lines)


def build_item(name, category, storage, status):
    return categorize_item(name, category, storage, status)


def issue_item(items, item_name, borrower, scene, date):
    item = find_item(items, item_name)
    if item is None:
        raise KeyError("Unknown item: " + str(item_name))
    if not is_available(item):
        raise ValueError("Item is not available: " + str(item_name))
    record_item_issue(item, borrower, scene, date)
    return item


def return_item(items, item_name, date):
    item = find_item(items, item_name)
    if item is None:
        raise KeyError("Unknown item: " + str(item_name))
    if item["status"] != "issued":
        raise ValueError("Item is not currently issued: " + str(item_name))
    record_item_return(item, date)
    return item


def summarize(items):
    available = []
    issued = []
    for item in items:
        if is_available(item):
            available.append(item)
        else:
            issued.append(item)
    return available, issued, count_by_category(items)
