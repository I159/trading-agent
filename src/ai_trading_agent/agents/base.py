import json
from abc import ABC, abstractmethod

from langchain_core.language_models import BaseLanguageModel
from redis.asyncio import Redis

from ai_trading_agent.client.exchange import ExchangeClient
from ai_trading_agent.models.agent import AgentRequest, AgentResponse


class Agent(ABC):
    def __init__(
        self,
        redis_client: Redis,
        exchange_client: ExchangeClient,
        llm: BaseLanguageModel,
    ):
        self.redis_client = redis_client
        self.exchange_client = exchange_client
        self.llm = llm

    @abstractmethod
    async def process(self, request: AgentRequest) -> AgentResponse:
        pass

    async def _get_state(self, state_key: str) -> dict | None:
        state_json = await self.redis_client.get(state_key)
        if state_json:
            return json.loads(state_json)
        return None

    async def _set_state(
        self, state_key: str, state: dict, ttl_seconds: int = 3600
    ) -> None:
        await self.redis_client.set(state_key, json.dumps(state), ex=ttl_seconds)

    def _get_state_key(self, symbol: str, task_id: str) -> str:
        return f"agent:{symbol}:{task_id}"
