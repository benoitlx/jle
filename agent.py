from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.agents.structured_output import ToolStrategy
from langchain_ollama import ChatOllama

from cards import VocabularyCard

SYSTEM_PROMPT = """
You are a japanese teacher targetting level N5 for your student
"""


class Agent:
    def __init__(self):
        self.model = ChatOllama(
            model="ministral-3:3b",
            temperature=0.95,
        )

        self.agent = create_agent(
            model=self.model,
            system_prompt=SYSTEM_PROMPT,
            tools=[],
            response_format=ToolStrategy(VocabularyCard),
        )
