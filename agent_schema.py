from pydantic import BaseModel, Field
from typing import List


class AgentResponse(BaseModel):
    """Structured response returned by the agent"""

    answer: str = Field(description="Final answer produced by the agent")
    sources: List[str] = Field(
        default_factory=list,
        description="List of source URLs used by the agent"
    )
