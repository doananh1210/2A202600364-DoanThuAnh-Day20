"""Command-line entrypoint for the lab starter."""

from typing import Annotated

import typer
from rich.console import Console
from rich.panel import Panel

from multi_agent_research_lab.core.config import get_settings
from multi_agent_research_lab.core.errors import StudentTodoError
from multi_agent_research_lab.core.schemas import ResearchQuery
from multi_agent_research_lab.core.state import ResearchState
from multi_agent_research_lab.graph.workflow import MultiAgentWorkflow
from multi_agent_research_lab.services.llm_client import LLMClient
from multi_agent_research_lab.observability.logging import configure_logging

app = typer.Typer(help="Multi-Agent Research Lab starter CLI")
console = Console()


def _init() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)


@app.command()
def baseline(
    query: Annotated[str, typer.Option("--query", "-q", help="Research query")],
) -> None:
    """Run a minimal single-agent baseline."""

    _init()
    request = ResearchQuery(query=query)
    state = ResearchState(request=request)
    
    llm = LLMClient()
    system_prompt = "Bạn là một trợ lý nghiên cứu đơn lẻ. Hãy trả lời câu hỏi sau bằng tiếng Việt một cách chi tiết."
    response = llm.complete(system_prompt, query)
    
    state.final_answer = response.content
    console.print(Panel.fit(state.final_answer, title="Single-Agent Baseline (Tiếng Việt)"))


@app.command("multi-agent")
def multi_agent(
    query: Annotated[str, typer.Option("--query", "-q", help="Research query")],
) -> None:
    """Run the multi-agent workflow."""

    _init()
    state = ResearchState(request=ResearchQuery(query=query))
    workflow = MultiAgentWorkflow()
    try:
        result = workflow.run(state)
        # Lưu trace ra file để người dùng lấy làm minh chứng
        import os
        import json
        os.makedirs("reports", exist_ok=True)
        with open("reports/trace.json", "w", encoding="utf-8") as f:
            json.dump(result.model_dump(), f, indent=2, ensure_ascii=False)
        console.print(Panel.fit("Trace chi tiết đã được lưu tại reports/trace.json", style="cyan"))
    except StudentTodoError as exc:
        console.print(Panel.fit(str(exc), title="Expected TODO", style="yellow"))
        raise typer.Exit(code=2) from exc
    console.print(result.model_dump_json(indent=2))


@app.command()
def benchmark(
    query: Annotated[str, typer.Option("--query", "-q", help="Research query")] = "AI là gì?",
) -> None:
    """Compare single-agent vs multi-agent and save report."""

    _init()
    from multi_agent_research_lab.evaluation.benchmark import run_benchmark
    from multi_agent_research_lab.evaluation.report import render_markdown_report
    import os

    console.print(f"[bold blue]Bắt đầu benchmark với câu hỏi: {query}[/bold blue]")

    # 1. Chạy Baseline
    def run_baseline(q: str):
        llm = LLMClient()
        state = ResearchState(request=ResearchQuery(query=q))
        response = llm.complete("Bạn là một trợ lý đơn lẻ.", q)
        state.final_answer = response.content
        return state

    console.print("Đang chạy Single-Agent Baseline...")
    _, m_baseline = run_benchmark("Single-Agent", query, run_baseline)

    # 2. Chạy Multi-Agent
    def run_multi(q: str):
        workflow = MultiAgentWorkflow()
        state = ResearchState(request=ResearchQuery(query=q))
        res = workflow.run(state)
        # Lưu trace của multi-agent vào file riêng
        import json
        with open("reports/multi_agent_trace.json", "w", encoding="utf-8") as f:
            json.dump(res.model_dump(), f, indent=2, ensure_ascii=False)
        return res

    console.print("Đang chạy Multi-Agent Workflow (có thể mất vài phút)...")
    _, m_multi = run_benchmark("Multi-Agent", query, run_multi)

    # 3. Tạo báo cáo
    report = render_markdown_report([m_baseline, m_multi])
    
    os.makedirs("reports", exist_ok=True)
    with open("reports/benchmark_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    console.print(Panel.fit("Báo cáo benchmark đã được lưu tại reports/benchmark_report.md", style="green"))
    console.print(report)


if __name__ == "__main__":
    app()
