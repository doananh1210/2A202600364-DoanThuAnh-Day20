"""LangGraph workflow skeleton."""

from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.state import ResearchState


from typing import Literal
from langgraph.graph import StateGraph, END

from multi_agent_research_lab.core.state import ResearchState
from multi_agent_research_lab.services.llm_client import LLMClient
from multi_agent_research_lab.services.search_client import SearchClient
from multi_agent_research_lab.agents.supervisor import SupervisorAgent
from multi_agent_research_lab.agents.researcher import ResearcherAgent
from multi_agent_research_lab.agents.analyst import AnalystAgent
from multi_agent_research_lab.agents.writer import WriterAgent
from multi_agent_research_lab.agents.critic import CriticAgent


class MultiAgentWorkflow:
    """Builds and runs the multi-agent graph using LangGraph."""

    def __init__(self):
        self.llm = LLMClient()
        self.search_client = SearchClient()
        
        self.supervisor = SupervisorAgent(self.llm)
        self.researcher = ResearcherAgent(self.llm, self.search_client)
        self.analyst = AnalystAgent(self.llm)
        self.writer = WriterAgent(self.llm)
        self.critic = CriticAgent(self.llm)

    def build(self):
        """Create a LangGraph graph."""
        builder = StateGraph(ResearchState)

        # Add nodes
        builder.add_node("supervisor", self.supervisor.run)
        builder.add_node("researcher", self.researcher.run)
        builder.add_node("analyst", self.analyst.run)
        builder.add_node("writer", self.writer.run)
        builder.add_node("critic", self.critic.run)

        # Set entry point
        builder.set_entry_point("supervisor")

        # Define transitions
        def route(state: ResearchState) -> Literal["researcher", "analyst", "writer", "critic", "end"]:
            next_step = state.route_history[-1]
            if next_step == "done":
                return "end"
            return next_step

        builder.add_conditional_edges(
            "supervisor",
            route,
            {
                "researcher": "researcher",
                "analyst": "analyst",
                "writer": "writer",
                "critic": "critic",
                "end": END
            }
        )

        # Workers always go back to supervisor
        builder.add_edge("researcher", "supervisor")
        builder.add_edge("analyst", "supervisor")
        builder.add_edge("writer", "supervisor")
        builder.add_edge("critic", "supervisor")

        return builder.compile()

    def run(self, state: ResearchState) -> ResearchState:
        """Execute the graph and return final state."""
        graph = self.build()
        # LangGraph invoke returns the final state (dict or pydantic model)
        # Note: LangGraph expects a dict if the state is not a specific type, 
        # but here we use ResearchState (Pydantic).
        final_output = graph.invoke(state)
        
        # If final_output is a dict, we might need to convert it back, 
        # but with Pydantic state it should return the model.
        if isinstance(final_output, dict):
            return ResearchState(**final_output)
        return final_output
