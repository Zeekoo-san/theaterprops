# === Stage 63: Проверка целостности ===
# Project: TheaterProps
"""Stage 63: data integrity checks and simple auto-repair helpers."""


def is_valid_name(name):
    return isinstance(name, str) and name.strip() != ""


def is_valid_category(category):
    valid = {"costume", "prop", "lighting", "sound", "furniture", "accessory"}
    return isinstance(category, str) and category.strip().lower() in valid


def is_valid_location(location):
    return isinstance(location, str) and location.strip() != ""


def is_valid_status(status):
    valid = {"available", "in_use", "damaged", "missing"}
    return isinstance(status, str) and status.strip().lower() in valid


def normalize_status(status):
    valid = {"available", "in_use", "damaged", "missing"}
    cleaned = status.strip().lower()
    if cleaned in valid:
        return cleaned
    return "available"


def check_and_repair(item):
    """Return a list of repair actions applied to the given item.

    Each action is a short string describing what was fixed. Items with
    valid data produce an empty list.
    """
    actions = []

    if not is_valid_name(item.get("name")):
        actions.append("empty_name")
        item["name"] = "Unknown Prop"

    if not is_valid_category(item.get("category")):
        actions.append("invalid_category")
        item["category"] = "accessory"

    if not is_valid_location(item.get("storage")):
        actions.append("empty_storage")
        item["storage"] = "Main Warehouse"

    if not is_valid_status(item.get("status")):
        actions.append("invalid_status")
        item["status"] = normalize_status(item.get("status"))

    return actions


def validate_scene(scene):
    return (
        is_valid_name(scene.get("name"))
        and is_valid_location(scene.get("location"))
        and isinstance(scene.get("props"), list)
    )


def repair_scene(scene):
    actions = []

    if not is_valid_name(scene.get("name")):
        actions.append("empty_scene_name")
        scene["name"] = "Untitled Scene"

    if not is_valid_location(scene.get("location")):
        actions.append("empty_scene_location")
        scene["location"] = "Stage"

    if not isinstance(scene.get("props"), list):
        actions.append("invalid_props")
        scene["props"] = []

    return actions
