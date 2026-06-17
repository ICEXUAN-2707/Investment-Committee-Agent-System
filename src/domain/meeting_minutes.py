from pydantic import BaseModel, Field
from typing import List, Literal

from .decision import Decision
from .critique import Critique


class MeetingMinutes(BaseModel):
    stock_symbol: str = Field(description="stock symbol")
    decisions: List[Decision] = Field(description="list of decisions")
    critiques: List[Critique] = Field(description="list of critiques")
    final_decision: Decision = Field(description="final decision")
    status: Literal["SUCCESS", "FAILED"] = Field(description="meeting status")