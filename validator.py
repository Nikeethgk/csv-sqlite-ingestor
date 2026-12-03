import re

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def clean_and_validate_row(row):
    """Returns a cleaned (name, email) tuple if valid, or None if malformed."""
    name = (row.get("name") or "").strip()
    email = (row.get("email") or "").strip().lower()

    if not name or not EMAIL_PATTERN.match(email):
        return None

    return name, email
