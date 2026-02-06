from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import asyncio
import json
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class AgentMessage:
    content: str
    agent_id: str
    message_type: str
    metadata: Dict[str, Any] = None

@dataclass
class AgentResponse:
    success: bool
    data: Any
    message: str
    agent_id: str

class BaseAgent(ABC):
    def __init__(self, agent_id: str, description: str):
        self.agent_id = agent_id
        self.description = description
        self.client = AsyncOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
        )
    
    @abstractmethod
    async def process(self, message: AgentMessage) -> AgentResponse:
        pass
    
    async def send_to_llm(self, prompt: str, system_prompt: str = None) -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        try:
            response = await self.client.chat.completions.create(
                model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4"),
                messages=messages,
                max_tokens=1000,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"

class AgentOrchestrator:
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.message_queue = asyncio.Queue()
    
    def register_agent(self, agent: BaseAgent):
        self.agents[agent.agent_id] = agent
    
    async def route_message(self, message: AgentMessage) -> AgentResponse:
        if message.agent_id in self.agents:
            return await self.agents[message.agent_id].process(message)
        return AgentResponse(False, None, f"Agent {message.agent_id} not found", "orchestrator")
    
    async def broadcast_message(self, message: AgentMessage) -> List[AgentResponse]:
        tasks = [agent.process(message) for agent in self.agents.values()]
        return await asyncio.gather(*tasks)