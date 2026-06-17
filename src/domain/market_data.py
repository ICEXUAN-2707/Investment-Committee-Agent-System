from pydantic import BaseModel, Field
from typing import Optional


class MarketData(BaseModel):
    symbol: str = Field(description="股票代码")
    current_price: float = Field(description="当前价格", gt=0)
    pe_ratio: float = Field(description="市盈率", ge=0)
    pb_ratio: float = Field(description="市净率", ge=0)
    roe: float = Field(description="净资产收益率")
    revenue_growth: float = Field(description="营收增长率")
    rsi: Optional[float] = Field(description="相对强弱指标", default=None, ge=0, le=100)
    macd: Optional[float] = Field(description="MACD指标", default=None)