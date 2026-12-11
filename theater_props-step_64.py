# === Stage 64: Замеры производительности ===
# Project: TheaterProps
import time
from collections import defaultdict


def build_demo_records(count):
    categories = ["sword", "crown", "cloak", "wand", "mask",
                  "shield", "scroll", "lamp", "crown", "wand"]
    storages = ["prop room", "stage left", "stage right", "dressing room",
                "cellar", "attic"]
    states = ["new", "used", "worn", "damaged", "clean"]
    record = {}
    for i in range(count):
        record["id"] = f"PROP-{i + 1:05d}"
        record["name"] = f"{categories[i % len(categories)]} #{(i % 12) + 1}"
        record["category"] = categories[i % len(categories)]
        record["storage"] = storages[i % len(storages)]
        record["state"] = states[i % len(states)]
    return record


def measure_dict_operations(records):
    store = dict()
    for rec in records:
        store[rec["id"]] = rec

    start = time.perf_counter()
    for rec in records:
        _ = store[rec["id"]]
        store[rec["id"] + "-x"] = rec
    end = time.perf_counter()
    return (end - start) / 1000.0


def measure_list_operations(records):
    items = list(records)

    start = time.perf_counter()
    for rec in records:
        _ = rec["name"]
    end = time.perf_counter()
    scan_time = (end - start) / 1000.0

    start = time.perf_counter()
    for rec in records:
        _ = rec["name"] in [r["name"] for r in items]
    end = time.perf_counter()
    scan_time_in_list = (end - start) / 1000.0

    return scan_time, scan_time_in_list


def measure_find_by_storage(records):
    by_storage = defaultdict(list)
    for rec in records:
        by_storage[rec["storage"]].append(rec)

    start = time.perf_counter()
    for rec in records:
        _ = by_storage[rec["storage"]][0]["name"]
    end = time.perf_counter()
    return (end - start) / 1000.0


def measure_find_by_category(records):
    by_category = defaultdict(list)
    for rec in records:
        by_category[rec["category"]].append(rec)

    start = time.perf_counter()
    for rec in records:
        _ = by_category[rec["category"]][0]["name"]
    end = time.perf_counter()
    return (end - start) / 1000.0


def measure_find_by_state(records):
    by_state = defaultdict(list)
    for rec in records:
        by_state[rec["state"]].append(rec)

    start = time.perf_counter()
    for rec in records:
        _ = by_state[rec["state"]][0]["name"]
    end = time.perf_counter()
    return (end - start) / 1000.0


def run_benchmark(records):
    results = defaultdict(dict)
    results["dict_lookup_insert"] = measure_dict_operations(records)
    results["list_scan"] = measure_list_operations(records)[0]
    results["list_membership_scan"] = measure_list_operations(records)[1]
    results["find_by_storage"] = measure_find_by_storage(records)
    results["find_by_category"] = measure_find_by_category(records)
    results["find_by_state"] = measure_find_by_state(records)
    return dict(results)


if __name__ == "__main__":
    demo = build_demo_records(1000)
    metrics = run_benchmark(demo)
    for key in sorted(metrics):
        print(f"{key}: {metrics[key]:.6f} s per record")
