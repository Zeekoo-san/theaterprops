# === Stage 45: Буфер журнала ===
# Project: TheaterProps
from collections import deque


class RingLog:
    """In-memory ring buffer of journal messages with a fixed capacity."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._messages = deque(maxlen=capacity)

    def __len__(self):
        return len(self._messages)

    def __iter__(self):
        return iter(self._messages)

    def __repr__(self):
        return f"RingLog(capacity={self.capacity}, messages={list(self._messages)})"

    def add(self, message):
        self._messages.append(message)

    def get_last(self, count=1):
        count = max(1, min(count, len(self._messages)))
        return list(self._messages)[-count:]

    def clear(self):
        self._messages.clear()
