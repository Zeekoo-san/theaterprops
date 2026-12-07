# === Stage 58: Повторяющиеся напоминания ===
# Project: TheaterProps
from datetime import date, timedelta


# TheaterProps - Stage 58 of 72
# Recurring reminder schedule helper for theater prop management.
# Defines a recurring reminder with a frequency and an anchor date.
# Provides methods to compute the next reminder date after a given date.
# Only the standard library is used.


class RecurringReminder:
    """A recurring reminder for theater props.

    Attributes:
        text: The reminder message describing what to check.
        frequency: One of 'daily', 'weekly', or 'monthly'.
        anchor: The date the recurring cycle starts from.
    """

    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

    def __init__(self, text, frequency, anchor):
        if frequency not in (self.DAILY, self.WEEKLY, self.MONTHLY):
            raise ValueError(
                "frequency must be 'daily', 'weekly', or 'monthly'"
            )
        if not isinstance(anchor, date):
            raise TypeError("anchor must be a date instance")
        self.text = text
        self.frequency = frequency
        self.anchor = anchor

    def next_date(self, after):
        """Return the next reminder date strictly after the given date.

        The returned date is the first reminder date that is greater than
        the provided date. For monthly frequency the day is clamped to the
        last valid day of the target month so the reminder always exists.
        """
        current = after
        while True:
            candidate = self._next_candidate(current)
            if candidate > current:
                return candidate
            current = candidate

    def _next_candidate(self, current):
        if self.frequency == self.DAILY:
            return current + timedelta(days=1)
        if self.frequency == self.WEEKLY:
            return current + timedelta(weeks=1)
        return self._first_of_next_month(current)

    def _first_of_next_month(self, current):
        year = current.year
        month = current.month + 1
        if month > 12:
            month = 1
            year += 1
        days_in_month = self._days_in_month(year, month)
        return date(year, month, days_in_month)

    @staticmethod
    def _days_in_month(year, month):
        if month == 12:
            next_month = date(year + 1, 1, 1)
        else:
            next_month = date(year, month + 1, 1)
        return (next_month - timedelta(days=1)).day
