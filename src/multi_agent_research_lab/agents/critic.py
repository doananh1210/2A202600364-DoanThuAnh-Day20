"""Optional critic agent skeleton for bonus work."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.state import ResearchState


class CriticAgent(BaseAgent):
    """Optional fact-checking and safety-review agent."""

    name = "critic"

    def run(self, state: ResearchState) -> ResearchState:
        """Validate final answer and append findings."""
        
        system_prompt = """Bạn là một Critic khắt khe. Nhiệm vụ của bạn là kiểm tra câu trả lời cuối cùng:
1. Có chính xác về mặt thực tế không?
2. Có trả lời đúng trọng tâm câu hỏi không?
3. Có lỗi logic hay mâu thuẫn nào không?
Hãy đưa ra đánh giá và đề xuất sửa đổi bằng tiếng Việt."""

        user_prompt = f"Câu hỏi: {state.request.query}\nCâu trả lời cuối cùng: {state.final_answer}\n\nHãy đánh giá:"
        
        response = self.llm.complete(system_prompt, user_prompt)
        # For simplicity, we just log the critique in analysis_notes or similar
        state.analysis_notes += f"\n\nCritique:\n{response.content.strip()}"
        
        return state
