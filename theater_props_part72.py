# === Stage 72: Версия и список изменений ===
# Project: TheaterProps
VERSION = "1.0.0"

CHANGES = [
    {
        "version": "1.0.0",
        "date": "2024-06-01",
        "notes": [
            "Initial release of TheaterProps project.",
            "Added Item entity with name, category, storage location, and condition.",
            "Added Issue entity for tracking props handed out to scenes.",
            "Implemented issue and return operations for props.",
            "Organized project into independent modules using the standard library.",
        ],
    }
]


def print_project_info():
    print("TheaterProps v" + VERSION)
    print("Recent changes:")
    for change in CHANGES:
        print("- v" + change["version"] + " (" + change["date"] + ")")
        for note in change["notes"]:
            print("    " + note)
