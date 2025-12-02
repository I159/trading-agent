from typing import Literal, Union

from pydantic import BaseModel, Field


class AnalyzeParams(BaseModel):
    candle_timeframe: str
    num_lookback_candles: int = Field(default=100, ge=1)
    analysis_type: str


class DiscoverParams(BaseModel):
    market_type: str
    minimum_volume: float = Field(default=0, ge=0)
    top_assets_count: int = Field(default=10, ge=1)


class RunParams(BaseModel):
    position_size_units: float = Field(gt=0)
    leverage_multiplier: float = Field(default=1, ge=1)
    stop_loss_percentage: float = Field(ge=0)
    take_profit_percentage: float = Field(gt=0)


class AgentRequest(BaseModel):
    task_id: str
    action: Literal["analyze", "discover", "run"]
    symbol: str
    params: Union[AnalyzeParams, DiscoverParams, RunParams] = Field(
        discriminator="action"
    )


class AgentResponse(BaseModel):
    task_id: str
    status: Literal["success", "error"]
    result: dict = Field(default_factory=dict)
    error: str = Field(default="")
