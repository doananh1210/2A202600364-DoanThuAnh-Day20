"""Writer agent skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.state import ResearchState


class WriterAgent(BaseAgent):
    """Produces final answer from research and analysis notes."""

    name = "writer"

    def run(self, state: ResearchState) -> ResearchState:
        """Populate `state.final_answer`."""
        
        system_prompt = """Bạn là một Writer chuyên nghiệp. Nhiệm vụ của bạn là tổng hợp các ghi chú nghiên cứu và phân tích để tạo ra một câu trả lời cuối cùng hoàn chỉnh, dễ hiểu và chuyên nghiệp bằng tiếng Việt.
Hãy trích dẫn các nguồn tin nếu có thể."""

        user_prompt = f"""Truy vấn ban đầu: {state.request.query}
Ghi chú nghiên cứu: {state.research_notes}
Ghi chú phân tích: {state.analysis_notes}

Hãy viết câu trả lời cuối cùng:"""

        response = self.llm.complete(system_prompt, user_prompt)
        state.final_answer = response.content.strip()
        
        return state
