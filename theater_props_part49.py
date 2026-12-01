# === Stage 49: Режим dry-run ===
# Project: TheaterProps
from __future__ import annotations


class DryRunException(Exception):
    """Raised when a mutating operation is attempted in dry-run mode."""


class Change:
    __slots__ = ("entity", "operation", "before", "after")

    def __init__(self, entity: str, operation: str, before: object, after: object):
        self.entity = entity
        self.operation = operation
        self.before = before
        self.after = after

    def __repr__(self) -> str:
        return f"Change({self.entity!r}, {self.operation!r}, {self.before!r}, {self.after!r})"


def build_dry_run_context(
    *,
    dry_run: bool = False,
    description: str | None = None,
    changes: list[Change] | None = None,
) -> dict:
    return {
        "dry_run": dry_run,
        "description": description,
        "changes": list(changes) if changes is not None else [],
    }


def describe_change(change: Change) -> str:
    if change.before is None:
        return (
            f"[DRY-RUN] {change.operation} '{change.entity}' "
            f"-> {change.after!r}"
        )
    return (
        f"[DRY-RUN] {change.operation} '{change.entity}': "
        f"{change.before!r} -> {change.after!r}"
    )


def print_dry_run_report(context: dict) -> None:
    description = context.get("description")
    changes = context.get("changes")
    print("=" * 48)
    if description:
        print(f"Dry-run simulation: {description}")
    else:
        print("Dry-run simulation")
    print("=" * 48)
    if not changes:
        print("(no changes would be applied)")
    for change in changes:
        print(describe_change(change))
    print("-" * 48)
    print("No state was modified.")


def guard_mutating_operation(context: dict, operation: str, entity: str) -> None:
    if context["dry_run"]:
        raise DryRunException(
            f"Refusing to perform '{operation}' on '{entity}' in dry-run mode"
        )


def record_change(
    changes: list[Change], operation: str, entity: str, before: object, after: object
) -> Change:
    change = Change(entity, operation, before, after)
    changes.append(change)
    return change
