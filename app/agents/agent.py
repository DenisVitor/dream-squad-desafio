from strands import Agent
from .tools import calculate
from app.config import OLLAMA_MODEL

agent = Agent(
    model=OLLAMA_MODEL,
    tools=[calculate],
)


def get_agent():
    return agent
