"""Input validation helpers."""
import re
from typing import Tuple, Optional
from app.models.opportunity import VALID_CATEGORIES

_EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def validate_signup(data: dict) -> Tuple[bool, Optional[str]]:
    full_name = (data.get("full_name") or "").strip()
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""
    confirm_password = data.get("confirm_password") or ""

    if not full_name:
        return False, "Full name is required"
    if not email:
        return False, "Email is required"
    if not _EMAIL_RE.match(email):
        return False, "Invalid email format"
    if not password:
        return False, "Password is required"
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    if password != confirm_password:
        return False, "Passwords do not match"
    return True, None


def validate_login(data: dict) -> Tuple[bool, Optional[str]]:
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""
    if not email or not password:
        return False, "Email and password are required"
    return True, None


def validate_opportunity(data: dict) -> Tuple[bool, Optional[str]]:
    required = {
        "opportunity_name": "Opportunity name is required",
        "duration": "Duration is required",
        "start_date": "Start date is required",
        "description": "Description is required",
        "category": "Category is required",
        "future_opportunities": "Future opportunities is required",
    }
    for field, msg in required.items():
        val = data.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            return False, msg

    category = data.get("category", "").strip()
    if category not in VALID_CATEGORIES:
        return False, f"Invalid category. Must be one of: {', '.join(VALID_CATEGORIES)}"

    max_applicants = data.get("max_applicants")
    if max_applicants is not None and max_applicants != "":
        try:
            v = int(max_applicants)
            if v < 1:
                return False, "Maximum applicants must be a positive number"
        except (ValueError, TypeError):
            return False, "Maximum applicants must be a valid number"

    return True, None
