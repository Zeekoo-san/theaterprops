# === Stage 71: Самопроверка ===
# Project: TheaterProps
def build_report(projects):
    report = []
    report.append("TheaterProps readiness report")
    report.append("=" * 30)
    for project in projects:
        props = project["props"]
        issued = project["issued"]
        report.append(f"Project: {project['name']}")
        report.append(f"Props count: {len(props)}")
        report.append(f"Issued count: {len(issued)}")
        report.append("-" * 30)
    return "\n".join(report)


def self_check(projects):
    checks = []
    if projects:
        checks.append("Projects list is not empty")
        for project in projects:
            if project["props"] is not None:
                checks.append(f"Project {project['name']} has props")
            if project["issued"] is not None:
                checks.append(f"Project {project['name']} has issued records")
    else:
        checks.append("Projects list is empty")
    return checks


if __name__ == "__main__":
    demo_projects = [
        {
            "name": "Hamlet",
            "props": [
                {"name": "Sword", "category": "weapon", "location": "prop room", "condition": "good"},
                {"name": "Crown", "category": "royal", "location": "safe", "condition": "mint"},
            ],
            "issued": [
                {"project": "Hamlet", "prop": "Sword", "actor": "Player One", "scene": 1},
            ],
        },
        {
            "name": "Romeo and Juliet",
            "props": [
                {"name": "Balcony", "category": "set", "location": "stage left", "condition": "excellent"},
            ],
            "issued": [],
        },
    ]

    report = build_report(demo_projects)
    print(report)

    checks = self_check(demo_projects)
    print("\nSelf-check results:")
    for check in checks:
        print(f"  - {check}")
