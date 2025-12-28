from datetime import datetime
from typing import Any, Dict, Optional


def format_datetime(dt: Optional[datetime]) -> Optional[str]:
    """Format datetime to ISO format string."""
    if dt is None:
        return None
    return dt.isoformat()


def parse_datetime(dt_str: Optional[str]) -> Optional[datetime]:
    """Parse ISO format string to datetime."""
    if dt_str is None:
        return None
    try:
        return datetime.fromisoformat(dt_str.replace('Z', '+00:00'))
    except (ValueError, AttributeError):
        return None


def dict_to_camel_case(data: Dict[str, Any]) -> Dict[str, Any]:
    """Convert dictionary keys from snake_case to camelCase."""
    result = {}
    for key, value in data.items():
        camel_key = ''.join(word.capitalize() if i > 0 else word 
                           for i, word in enumerate(key.split('_')))
        result[camel_key] = value
    return result


def calculate_percentage(part: float, whole: float) -> float:
    """Calculate percentage."""
    if whole == 0:
        return 0.0
    return round((part / whole) * 100, 2)

