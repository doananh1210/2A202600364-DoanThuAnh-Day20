import pytest

from multi_agent_research_lab.agents import SupervisorAgent
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.schemas import ResearchQuery
from multi_agent_research_lab.core.state import ResearchState


from unittest.mock import MagicMock

def test_supervisor_initialization() -> None:
    mock_llm = MagicMock()
    agent = SupervisorAgent(llm=mock_llm)
    assert agent.name == "supervisor"
    assert agent.llm == mock_llm
