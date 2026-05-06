"""Benchmark report rendering."""

from multi_agent_research_lab.core.schemas import BenchmarkMetrics


def render_markdown_report(metrics: list[BenchmarkMetrics]) -> str:
    """Render benchmark metrics to markdown.

    TODO(student): Add richer analysis, examples, screenshots, and trace links.
    """

    lines = [
        "# Báo cáo Benchmark Nghiên cứu", 
        "", 
        "Hệ thống so sánh hiệu suất giữa Single-Agent (cơ bản) và Multi-Agent (phức hợp) sử dụng Ollama.",
        "",
        "| Tên lượt chạy | Thời gian (s) | Chi phí (USD) | Chất lượng | Ghi chú |", 
        "|---|---:|---:|---:|---|",
    ]
    for item in metrics:
        cost = "0.0000" if item.estimated_cost_usd is None else f"{item.estimated_cost_usd:.4f}"
        quality = "" if item.quality_score is None else f"{item.quality_score:.1f}"
        lines.append(f"| {item.run_name} | {item.latency_seconds:.2f} | {cost} | {quality} | {item.notes} |")
    
    lines.append("\n## Phân tích")
    lines.append("- **Single-Agent**: Thường nhanh hơn nhưng có thể thiếu chiều sâu.")
    lines.append("- **Multi-Agent**: Chậm hơn do có nhiều bước điều phối, nhưng kết quả thường chi tiết và được kiểm chứng qua nhiều agent.")
    
    return "\n".join(lines) + "\n"
