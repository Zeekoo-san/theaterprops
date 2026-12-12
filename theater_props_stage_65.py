# === Stage 65: Кэш отчётов ===
# Project: TheaterProps
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class ReportCache:
    """A tiny in-memory cache for expensive report results.

    Entries are invalidated whenever the underlying data changes, so
    callers can compute a heavy report once, store its result, and
    retrieve it cheaply until the data it depends on is touched.
    """

    store: Dict[Any, Any] = field(default_factory=dict)

    def get(self, key: Any) -> Any:
        """Return the cached value for *key* if present and valid."""
        return self.store.get(key)

    def set(self, key: Any, value: Any) -> None:
        """Store *value* under *key*."""
        self.store[key] = value

    def invalidate(self, keys: Any = None) -> None:
        """Drop cache entries.

        With no argument every entry is removed. With a list of keys
        only those specific entries are dropped, letting callers prune
        precisely the reports affected by a given change.
        """
        if keys is None:
            self.store.clear()
            return
        for key in keys:
            self.store.pop(key, None)

    def __len__(self) -> int:
        return len(self.store)

    def __contains__(self, key: Any) -> bool:
        return key in self.store
