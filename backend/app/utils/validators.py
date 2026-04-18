from datetime import datetime


# -----------------------------
# VALIDATE YEAR
# -----------------------------
def validate_year(year: int) -> int:
    current_year = datetime.now().year

    if year <= 0:
        raise ValueError("Year must be greater than 0")

    if year > current_year:
        raise ValueError("Year cannot be in the future")

    return year


# -----------------------------
# VALIDATE TITLE / AUTHOR
# -----------------------------
def validate_string(value: str, field_name: str) -> str:
    if not value or not value.strip():
        raise ValueError(f"{field_name} cannot be empty")

    return value.strip()


# -----------------------------
# VALIDATE PAGINATION
# -----------------------------
def validate_pagination(limit: int, offset: int):
    if limit <= 0:
        raise ValueError("Limit must be greater than 0")

    if offset < 0:
        raise ValueError("Offset cannot be negative")

    return limit, offset


# -----------------------------
# VALIDATE BORROW ACTION
# -----------------------------
def validate_borrow(available: bool):
    if not available:
        raise ValueError("Book is already borrowed")


# -----------------------------
# VALIDATE RETURN ACTION
# -----------------------------
def validate_return(available: bool):
    if available:
        raise ValueError("Book is already available")