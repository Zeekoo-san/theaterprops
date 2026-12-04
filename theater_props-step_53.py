# === Stage 53: Отмена и повтор ===
# Project: TheaterProps
from collections import deque


class OperationStack:
    """A stack of issued and returned props operations.

    Each entry is a tuple describing the action performed and the item
    involved, enabling undo of the most recent operation and replay
    of the entire history.
    """

    def __init__(self):
        self._stack = deque()

    def push(self, kind, item_id, item_name):
        self._stack.append((kind, item_id, item_name))

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot undo: operation stack is empty")
        return self._stack.pop()

    def undo_last(self):
        entry = self.pop()
        kind, item_id, item_name = entry
        if kind == "issue":
            print(f"Undid issue of '{item_name}' ({item_id}). Item returned to storage.")
        else:
            print(f"Undid return of '{item_name}' ({item_id}). Item marked as issued.")
        return True

    def undo_all(self):
        while not self.is_empty():
            self.undo_last()
        return True

    def replay(self):
        print("Replaying operation history:")
        for entry in reversed(self._stack):
            kind, item_id, item_name = entry
            print(f"  {kind} -> '{item_name}' ({item_id})")
        return True

    def is_empty(self):
        return not self._stack

    def __len__(self):
        return len(self._stack)
