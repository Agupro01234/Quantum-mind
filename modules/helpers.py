from datetime import datetime
import re


def format_datetime(value=None):

    if value is None:
        value = datetime.now()

    return value.strftime("%B %d, %Y at %I:%M %p")


def clean_text(text):

    if not isinstance(text, str):
        return ""

    return re.sub(r"\s+", " ", text).strip()


def truncate_text(text, max_length=150):

    text = clean_text(text)

    if len(text) <= max_length:
        return text

    return text[:max_length].rstrip() + "..."


def validate_email(email):

    if not isinstance(email, str):
        return False

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return bool(re.fullmatch(pattern, email))


def generate_reference(prefix="QM"):

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    return f"{prefix}-{timestamp}"


def get_status_label(status):

    labels = {
        "In Progress": "Currently researching",
        "Completed": "Research completed",
        "Paused": "Research paused"
    }

    return labels.get(status, "Unknown status")
