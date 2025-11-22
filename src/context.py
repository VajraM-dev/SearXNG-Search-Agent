from dataclasses import dataclass, field
from typing import Literal
from datetime import date, timedelta

def last_7_days_range_str(today: date | None = None) -> str:
    """
    Return an ISO date range string "YYYY-MM-DD..YYYY-MM-DD"
    covering the last 7 days up to today (inclusive).
    """
    if today is None:
        today = date.today()
    start = today - timedelta(days=7)
    return start.isoformat()

@dataclass
class Context:
    num_results: int = 5
    start_date: str = field(default_factory=last_7_days_range_str)
    end_date: str = field(default_factory=lambda: date.today().isoformat())
    categories: Literal["general", "news", "finance"] = "general"
    search_type: Literal["AI", "Market"] = "AI"