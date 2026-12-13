# === Stage 66: Индексы по полям ===
# Project: TheaterProps
from collections import defaultdict


class PropsIndex:
    def __init__(self):
        self._by_name = defaultdict(list)
        self._by_category = defaultdict(list)

    def add(self, name, category, item_id):
        self._by_name[name].append(item_id)
        self._by_category[category].append(item_id)

    def remove(self, name, category, item_id):
        self._by_name[name] = [i for i in self._by_name[name] if i != item_id]
        self._by_category[category] = [
            i for i in self._by_category[category] if i != item_id
        ]

    def find_by_name(self, name):
        return list(self._by_name.get(name, ()))

    def find_by_category(self, category):
        return list(self._by_category.get(category, ()))


def build_index(lookup):
    index = PropsIndex()
    for item_id, item in lookup.items():
        index.add(item["name"], item["category"], item_id)
    return index


def search_items(index, name=None, category=None):
    matches = set()
    if name is not None:
        matches.update(index.find_by_name(name))
    if category is not None:
        matches.update(index.find_by_category(category))
    return sorted(matches)
