from dataclasses import dataclass
from typing import Literal
from datetime import date

@dataclass
class Context:
    search_type: Literal['web_search_agent', "research_assistant"] = 'web_search_agent'
    num_results: int = 3
    todays_date: str = date.today().isoformat()