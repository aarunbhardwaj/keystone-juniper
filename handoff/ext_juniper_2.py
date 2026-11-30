"""Helper for list (AC-HANDOFF-LIST-1)."""


def normalize_summary(text: str) -> str:
    """Collapse whitespace so equal summaries compare equal (AC-HANDOFF-LIST-1)."""
    return " ".join(text.split())
