"""Researcher agent skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.state import ResearchState


class ResearcherAgent(BaseAgent):
    """Collects sources and creates concise research notes."""

    name = "researcher"

    def run(self, state: ResearchState) -> ResearchState:
        """Populate `state.sources` and `state.research_notes`."""
        
        # Tìm kiếm thông tin
        search_results = self.search_client.search(state.request.query)
        state.sources.extend(search_results)
        
        # Tổng hợp ghi chú nghiên cứu bằng LLM
        sources_text = "\n".join([f"- {s.title}: {s.snippet}" for s in search_results])
        
        system_prompt = "Bạn là một Researcher chuyên nghiệp. Hãy tổng hợp các thông tin tìm kiếm được thành các ghi chú nghiên cứu ngắn gọn, súc tích bằng tiếng Việt."
        user_prompt = f"Truy vấn: {state.request.query}\n\nNguồn tin:\n{sources_text}\n\nHãy tạo ghi chú nghiên cứu:"
        
        response = self.llm.complete(system_prompt, user_prompt)
        state.research_notes = response.content.strip()
        
        return state
