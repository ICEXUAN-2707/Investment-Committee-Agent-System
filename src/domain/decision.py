from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import List

from .action_type import ActionType


class Decision(BaseModel):
    agent_name: str = Field(description="做出决策的智能体名称")
    action: ActionType = Field(description="决策类型")
    confidence: int = Field(description="置信度 (0-100)", ge=0, le=100)
    arguments: List[str] = Field(description="决策依据的理由列表")
    timestamp: datetime = Field(description="决策时间戳")

    @field_validator("confidence")
    @classmethod
    def validate_confidence(cls, v: int) -> int:
        if not (0 <= v <= 100):
            raise ValueError("confidence must be between 0 and 100")
        return v