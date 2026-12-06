# === Stage 57: Напоминания ===
# Project: TheaterProps
from datetime import date


def is_expired(due_date, today=None):
    """Return True if the due date is strictly before today."""
    if today is None:
        today = date.today()
    return due_date < today


class TheaterProp:
    def __init__(self, name, category, storage_location, condition, due_date=None):
        self.name = name
        self.category = category
        self.storage_location = storage_location
        self.condition = condition
        self.due_date = due_date
        self.checked_out = False

    @property
    def is_overdue(self):
        if self.due_date is None:
            return False
        return is_expired(self.due_date)

    def checkout(self):
        self.checked_out = True
        return self

    def return_item(self):
        self.checked_out = False
        return self

    def extend_due_date(self, days):
        if self.due_date is None:
            self.due_date = date.today()
        self.due_date = self.due_date + timedelta(days=days)
        return self


def list_overdue_props(props, today=None):
    """Return a list of props whose due date has passed."""
    return [p for p in props if p.is_overdue and p.due_date is not None]


def send_overdue_reminders(overdue_props):
    """Build reminder messages for all overdue props."""
    reminders = []
    for prop in overdue_props:
        days_over = (date.today() - prop.due_date).days
        reminder = (
            f"REMINDER: '{prop.name}' ({prop.category}) at {prop.storage_location} "
            f"is overdue by {days_over} day(s)."
        )
        reminders.append(reminder)
    return reminders


if __name__ == "__main__":
    import timedelta

    props = [
        TheaterProp("Sword", "Props", "Room A", "Good", date(2025, 1, 1)),
        TheaterProp("Crown", "Props", "Room A", "Good", date(2025, 12, 31)),
        TheaterProp("Mask", "Costumes", "Room B", "Worn", date(2025, 6, 15)),
    ]

    overdue = list_overdue_props(props)
    print(f"Overdue items: {len(overdue)}")
    for reminder in send_overdue_reminders(overdue):
        print(reminder)
