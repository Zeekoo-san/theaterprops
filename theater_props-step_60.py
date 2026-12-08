# === Stage 60: Тесты запросов ===
# Project: TheaterProps
from typing import List, Dict, Callable, Any


class PropsCollection:
    def __init__(self, items: List[Dict[str, Any]]):
        self._items = items

    def filter_by_category(self, category: str) -> List[Dict[str, Any]]:
        return [item for item in self._items if item.get("category") == category]

    def filter_by_location(self, location: str) -> List[Dict[str, Any]]:
        return [item for item in self._items if item.get("storage") == location]

    def filter_by_status(self, status: str) -> List[Dict[str, Any]]:
        return [item for item in self._items if item.get("condition") == status]

    def filter_by_multiple(self, **kwargs) -> List[Dict[str, Any]]:
        return [
            item
            for item in self._items
            if all(item.get(key) == value for key, value in kwargs.items())
        ]

    def sort_by(self, key: str, reverse: bool = False) -> List[Dict[str, Any]]:
        return sorted(self._items, key=lambda item: item.get(key, ""), reverse=reverse)

    def search(self, query: str, field: str = "name") -> List[Dict[str, Any]]:
        query = query.lower()
        return [
            item for item in self._items if query in str(item.get(field, "")).lower()
        ]

    def get(self, index: int) -> Dict[str, Any]:
        return self._items[index]

    def __len__(self) -> int:
        return len(self._items)
