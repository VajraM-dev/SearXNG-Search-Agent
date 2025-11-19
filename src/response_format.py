from pydantic import BaseModel, HttpUrl, Field
from enum import Enum
from typing import Literal


class SearchMode(str, Enum):
    RESEARCH = "research"
    GENERAL = "general"


class ConfidenceLevel(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


# General Search Models
class SearchResult(BaseModel):
    title: str
    url: HttpUrl
    snippet: str
    engine: str
    score: float = Field(ge=0, le=1)


class GeneralSearchResponse(BaseModel):
    mode: Literal["general"] = "general"
    query: str
    results: list[SearchResult]
    total: int
    search_time: float


# Research Models
class Finding(BaseModel):
    claim: str
    sources: list[HttpUrl]
    context: str
    reliability: str


class ResearchResponse(BaseModel):
    mode: Literal["research"] = "research"
    query: str
    findings: list[Finding]
    synthesis: str
    confidence: ConfidenceLevel
    gaps: list[str] = Field(default_factory=list)
    sources: list[HttpUrl]

# Union Model
SearchResponse = GeneralSearchResponse | ResearchResponse