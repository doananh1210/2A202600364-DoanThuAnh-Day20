"""Analyst agent skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.state import ResearchState


class AnalystAgent(BaseAgent):
    """Turns research notes into structured insights."""

    name = "analyst"

    def run(self, state: ResearchState) -> ResearchState:
        """Populate `state.analysis_notes`."""
        
        system_prompt = """Bạn là một Analyst chuyên sâu. Nhiệm vụ của bạn là:
1. Trích xuất các ý chính từ ghi chú nghiên cứu.
2. Phân tích các luận điểm, so sánh các quan điểm khác nhau.
3. Chỉ ra các điểm còn yếu hoặc cần làm rõ.
Tất cả phân tích phải bằng tiếng Việt."""

        user_prompt = f"Ghi chú nghiên cứu:\n{state.research_notes}\n\nHãy phân tích chuyên sâu:"
        
        response = self.llm.complete(system_prompt, user_prompt)
        state.analysis_notes = response.content.strip()
        
        return state
