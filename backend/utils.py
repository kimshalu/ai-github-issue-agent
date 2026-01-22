from typing import List, Any


def truncate_text(text: str, max_length: int = 2000) -> str:
    """
    Prevents sending extremely long text to the LLM.
    Avoids token overflow and improves response quality.
    """
    if not text:
        return ""
    return text[:max_length]


def safe_list(items: List[Any], max_items: int = 3) -> List[Any]:
    """
    Safely returns a limited list.
    Handles None or empty values gracefully.
    """
    if not items:
        return []
    return items[:max_items]


def normalize_issue_type(issue_type: str) -> str:
    """
    Ensures issue type strictly matches allowed values.
    """
    allowed = {
        "bug",
        "feature_request",
        "documentation",
        "question",
        "other"
    }
    return issue_type if issue_type in allowed else "other"
