"""Base agent contract.

The concrete agent classes intentionally contain TODOs. The goal is to force students
to make design decisions instead of receiving a finished implementation.
"""

from abc import ABC, abstractmethod
from typing import Any

from multi_agent_research_lab.core.state import ResearchState


class BaseAgent(ABC):
    """Minimal interface every agent must implement."""

    name: str

    def __init__(self, llm: Any, search_client: Any = None):
        self.llm = llm
        self.search_client = search_client

    @abstractmethod
    def run(self, state: ResearchState) -> ResearchState:
        """Read and update shared state, then return it."""
