# === Stage 67: Генератор демо-данных ===
# Project: TheaterProps
import random
import string

CATEGORIES = ["weapons", "clothing", "decor", "props", "furniture"]
STORAGE = ["prop room", "stage cabinet", "dressing room", "cellar"]
STATES = ["new", "used", "damaged", "lost"]


def _rand_id(prefix, length=6):
    return prefix + "".join(random.choices(string.ascii_uppercase + string.digits, k=length))


def _random_name():
    adjectives = ["royal", "ancient", "golden", "silver", "crimson", "mystic"]
    nouns = ["sword", "mask", "crown", "cloak", "torch", "chalice", "wand", "throne"]
    return f"{random.choice(adjectives)}_{random.choice(nouns)}".capitalize()


def generate_items(count, seed=42):
    rng = random.Random(seed)
    items = []
    for _ in range(count):
        name = _random_name()
        item = dict(
            id=_rand_id("ITM"),
            name=name,
            category=rng.choice(CATEGORIES),
            storage=rng.choice(STORAGE),
            state=rng.choice(STATES),
        )
        items.append(item)
    return items


def generate_scenes(count, seed=42):
    rng = random.Random(seed)
    scenes = []
    for i in range(1, count + 1):
        scene = dict(
            id=_rand_id("SCN"),
            name=f"Scene {i}",
            props=rng.sample(range(count), rng.randint(0, count)),
        )
        scenes.append(scene)
    return scenes


def generate_issues(items, scenes, count, seed=42):
    rng = random.Random(seed)
    issues = []
    for i in range(1, count + 1):
        scene = rng.choice(scenes)
        item = rng.choice(items)
        issue = dict(
            id=_rand_id("ISS"),
            item_id=item["id"],
            scene_id=scene["id"],
            type=rng.choice(["issue", "return"]),
            date=f"2024-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
        )
        issues.append(issue)
    return issues


def generate_demo_data(item_count=100, scene_count=20, issue_count=500, seed=42):
    items = generate_items(item_count, seed)
    scenes = generate_scenes(scene_count, seed)
    issues = generate_issues(items, scenes, issue_count, seed)
    return items, scenes, issues
