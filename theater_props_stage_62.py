# === Stage 62: Проверки на случайных данных ===
# Project: TheaterProps
import random


def check_props_data(
    name,
    category,
    storage,
    condition,
    seed,
    name_min_len=1,
    name_max_len=30,
    valid_categories=("道具", "服装", "布景", "灯光", "音响"),
    valid_conditions=("良好", "可用", "损坏", "待修"),
):
    """Validate random theater prop data using a fixed seed."""
    random.seed(seed)

    errors = []

    if not isinstance(name, str):
        errors.append("name must be a string")
    elif len(name) < name_min_len or len(name) > name_max_len:
        errors.append(f"name length {len(name)} out of bounds")

    if category not in valid_categories:
        errors.append(f"invalid category: {category}")

    if not isinstance(storage, str) or len(storage.strip()) == 0:
        errors.append("storage must be a non-empty string")

    if condition not in valid_conditions:
        errors.append(f"invalid condition: {condition}")

    if errors:
        raise ValueError(
            "Invalid props data: " + "; ".join(errors)
        )

    return True


def generate_random_props(
    seed=0,
    count=10,
    name_min_len=1,
    name_max_len=30,
    categories=("道具", "服装", "布景", "灯光", "音响"),
    conditions=("良好", "可用", "损坏", "待修"),
):
    """Generate a list of random theater prop records."""
    random.seed(seed)
    props = []
    for _ in range(count):
        name = "".join(random.choice("ABCDEF") for _ in range(random.randint(name_min_len, name_max_len)))
        category = random.choice(categories)
        storage = f"Shelf-{random.randint(1, 50)}"
        condition = random.choice(conditions)
        props.append({"name": name, "category": category, "storage": storage, "condition": condition})
    return props


def assert_valid_random_props(props, seed=0):
    """Run property checks on a list of random prop records."""
    for index, props in enumerate(props):
        check_props_data(
            props["name"],
            props["category"],
            props["storage"],
            props["condition"],
            seed + index,
        )
    return True


if __name__ == "__main__":
    sample = generate_random_props(seed=42, count=5)
    assert_valid_random_props(sample, seed=42)
    print("All checks passed for", len(sample), "random props")
