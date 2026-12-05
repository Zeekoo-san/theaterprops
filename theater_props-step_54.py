# === Stage 54: Постраничная навигация ===
# Project: TheaterProps
"""Page navigation for TheaterProps (stage 54).

A small, self-contained module providing forward/backward pagination that
does not depend on any particular interactive terminal. It works purely with
data, so it can be driven by tests or by other modules.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator, List, Optional

Page = int
PAGE_SIZE = 5


@dataclass(frozen=True)
class PageResult:
    items: List[object]
    current: Page
    total_pages: int
    has_next: bool
    has_previous: bool


def paginate(items, page: Page, page_size: int = PAGE_SIZE) -> PageResult:
    """Return the slice of *items* for *page* plus navigation metadata."""
    if page_size <= 0:
        raise ValueError("page_size must be positive")
    if page < 0:
        raise ValueError("page must not be negative")
    total = len(items)
    total_pages = max(1, (total + page_size - 1) // page_size)
    page = min(max(page, 0), total_pages - 1)
    start = page * page_size
    end = start + page_size
    return PageResult(
        items=items[start:end],
        current=page,
        total_pages=total_pages,
        has_next=page < total_pages - 1,
        has_previous=page > 0,
    )


def page_iterator(items, page_size: int = PAGE_SIZE) -> Iterator[PageResult]:
    """Yield every page of *items* in order, one PageResult at a time."""
    total_pages = max(1, (len(items) + page_size - 1) // page_size)
    for page in range(total_pages):
        yield paginate(items, page, page_size)


def move_page(result: PageResult, direction: str) -> PageResult:
    """Return a new PageResult shifted one step in *direction*.

    *direction* is one of "next" or "previous". Moving past the ends keeps
    the current boundary page instead of raising, so callers can loop freely.
    """
    if direction == "next":
        step = 1
    elif direction == "previous":
        step = -1
    else:
        raise ValueError("direction must be 'next' or 'previous'")
    new_page = min(max(result.current + step, 0), result.total_pages - 1)
    return paginate(result.items, new_page, PAGE_SIZE)


def total_pages(items, page_size: int = PAGE_SIZE) -> int:
    """Number of pages needed to display *items* with *page_size* per page."""
    return max(1, (len(items) + page_size - 1) // page_size)
