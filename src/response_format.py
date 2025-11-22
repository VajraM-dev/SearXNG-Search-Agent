from pydantic import BaseModel, HttpUrl, Field
from enum import Enum


class ConfidenceLevel(str, Enum):
    """Confidence level for research synthesis"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class SearchResult(BaseModel):
    """Individual search result from a search engine"""
    title: str = Field(description="Title of the search result")
    url: HttpUrl = Field(description="URL of the source")
    snippet: str = Field(description="Brief excerpt from the source")
    engine: str = Field(description="Search engine that provided this result")
    score: float = Field(ge=0, le=1, description="Relevance score (0-1)")


class Finding(BaseModel):
    """Key discovery with supporting evidence"""
    claim: str = Field(description="Factual statement or key discovery")
    sources: list[HttpUrl] = Field(description="URLs supporting this claim")
    context: str = Field(description="Relevant background information")
    reliability: str = Field(description="Assessment of source quality")


class SearchResponse(BaseModel):
    """Unified intelligent search response"""
    query: str = Field(description="Original search query")
    results: list[SearchResult] = Field(
        description="Raw search results with rankings"
    )
    findings: list[Finding] = Field(
        description="Key discoveries extracted from results"
    )
    synthesis: str = Field(
        description="Analysis and conclusions from the search"
    )
    confidence: ConfidenceLevel = Field(
        description="Confidence level in the findings"
    )
    gaps: list[str] = Field(
        default_factory=list,
        description="Unanswered questions or contradictions found"
    )
    sources: list[HttpUrl] = Field(
        description="All unique URLs referenced"
    )
    total: int = Field(description="Total number of results found")