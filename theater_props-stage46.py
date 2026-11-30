# === Stage 46: Просрочки возврата ===
# Project: TheaterProps
def find_overdue_items(checkouts):
    """Return the list of checkout identifiers that were not returned on time.

    A checkout is overdue when its due date is earlier than the date it was
    actually returned.  Checkouts that were never returned are also overdue,
    unless a flag says the item is currently checked out.
    """
    overdue = []
    for checkout in checkouts:
        if not checkout.is_overdue():
            continue
        if checkout.returned:
            continue
        if checkout.checked_out:
            continue
        overdue.append(checkout.identifier)
    return overdue


def summarize_overdue(checkouts):
    """Print a short report of overdue items for a training exercise."""
    overdue = find_overdue_items(checkouts)
    print("Overdue items:")
    if overdue:
        for identifier in overdue:
            print("  " + identifier)
    else:
        print("  none")
