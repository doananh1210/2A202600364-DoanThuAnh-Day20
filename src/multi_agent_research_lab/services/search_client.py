"""Search client abstraction for ResearcherAgent."""

from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.schemas import SourceDocument


class SearchClient:
    """Provider-agnostic search client skeleton."""

    def search(self, query: str, max_results: int = 5) -> list[SourceDocument]:
        """Search for documents relevant to a query.

        Using a mock implementation for local execution without API keys.
        """
        # Trả về kết quả tìm kiếm giả lập bằng tiếng Việt
        return [
            SourceDocument(
                title=f"Kết quả nghiên cứu về {query} - Phần 1",
                snippet=f"Đây là nội dung nghiên cứu chi tiết về {query}. Nó bao gồm các thông tin quan trọng và dữ liệu mới nhất.",
                url="https://example.com/res-1",
                metadata={"source": "mock"}
            ),
            SourceDocument(
                title=f"Báo cáo phân tích {query}",
                snippet=f"Phân tích chuyên sâu về {query} cho thấy xu hướng tăng trưởng và các yếu tố ảnh hưởng chính.",
                url="https://example.com/res-2",
                metadata={"source": "mock"}
            )
        ]
