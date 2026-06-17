from pydantic import BaseModel, Field
from typing import Literal


class Critique(BaseModel):
    source_agent: str = Field(description="source agent name")
    target_agent: str = Field(description="target agent name")
    content: str = Field(description="critique content")
    severity: Literal["LOW", "MEDIUM", "HIGH"] = Field(description="severity level")