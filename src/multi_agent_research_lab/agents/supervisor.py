"""Supervisor / router skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.state import ResearchState


class SupervisorAgent(BaseAgent):
    """Decides which worker should run next and when to stop."""

    name = "supervisor"

    def run(self, state: ResearchState) -> ResearchState:
        """Update `state.route_history` with the next route."""
        
        system_prompt = """Bạn là một Supervisor điều phối hệ thống nghiên cứu đa agent. 
Nhiệm vụ của bạn là quyết định bước tiếp theo dựa trên trạng thái hiện tại:
- 'researcher': Nếu cần tìm thêm thông tin thô hoặc dữ liệu.
- 'analyst': Nếu đã có thông tin nhưng cần phân tích, tổng hợp hoặc đánh giá độ tin cậy.
- 'writer': Nếu đã đủ thông tin và phân tích để viết câu trả lời cuối cùng.
- 'done': Nếu câu trả lời cuối cùng đã hoàn thiện và đáp ứng yêu cầu.

Quy tắc:
1. Luôn bắt đầu bằng 'researcher' nếu chưa có ghi chú nào.
2. Sau khi 'researcher' có ghi chú, thường chuyển sang 'analyst'.
3. Sau khi 'analyst' hoàn tất, chuyển sang 'writer'.
4. Giới hạn số bước lặp để tránh vòng lặp vô tận.

Bạn CHỈ được trả về một trong các từ khóa sau: researcher, analyst, writer, done."""

        user_prompt = f"""Truy vấn người dùng: {state.request.query}
Lịch sử lộ trình: {state.route_history}
Ghi chú nghiên cứu (Researcher): {state.research_notes}
Ghi chú phân tích (Analyst): {state.analysis_notes}
Kết quả cuối cùng (Writer): {state.final_answer}

Bước tiếp theo là gì?"""

        response = self.llm.complete(system_prompt, user_prompt)
        next_step = response.content.strip().lower()
        
        # Validation and fallback
        allowed_steps = ["researcher", "analyst", "writer", "done"]
        if next_step not in allowed_steps:
            next_step = "done"  # Fallback
            
        state.route_history.append(next_step)
        return state
