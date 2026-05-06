# Báo cáo Kết quả Lab: Hệ thống Nghiên cứu Đa Agent (Multi-Agent Research System)

## 1. Giới thiệu tổng quan
Dự án này triển khai một hệ thống nghiên cứu tự động dựa trên kiến trúc **Multi-Agent Systems**. Hệ thống sử dụng mô hình ngôn ngữ lớn (LLM) chạy cục bộ qua **Ollama** 

Mục tiêu của hệ thống là tiếp nhận một truy vấn nghiên cứu, sau đó điều phối các agent chuyên biệt để tìm kiếm, phân tích và tổng hợp thành một câu trả lời chất lượng cao.

## 2. Kiến trúc hệ thống
Hệ thống được xây dựng trên khung **LangGraph**, bao gồm các thành phần:

- **Supervisor (Người điều phối):** Đóng vai trò là "bộ não", quyết định agent nào sẽ làm việc tiếp theo dựa trên lịch sử nghiên cứu.
- **Researcher (Người nghiên cứu):** Thực hiện tìm kiếm thông tin từ các nguồn dữ liệu (hiện đang sử dụng Mock Search Client tiếng Việt).
- **Analyst (Người phân tích):** Trích xuất các ý chính, so sánh các quan điểm và đánh giá độ tin cậy của thông tin.
- **Writer (Người viết bài):** Tổng hợp toàn bộ dữ liệu thành một bài viết hoàn chỉnh, chuyên nghiệp.
- **Critic (Người phê bình):** Kiểm tra lỗi logic, tính chính xác và đưa ra góp ý hoàn thiện.

## 3. Các tính năng nổi bật
- **Local LLM Integration:** Tích hợp thành công với **Ollama (mô hình llama3)**, đảm bảo quyền riêng tư và không tốn chi phí API.
- **Automated Benchmarking:** Tích hợp công cụ so sánh hiệu suất giữa hệ thống đơn agent và đa agent.
- **Local Tracing:** Hệ thống tự động xuất file `trace.json` để theo dõi luồng suy nghĩ của các agent mà không cần công cụ bên thứ ba.

## 4. Kết quả Benchmark
Dựa trên các lượt chạy thử nghiệm, hệ thống cho thấy sự khác biệt rõ rệt:

| Chỉ số | Single-Agent (Baseline) | Multi-Agent System |
|---|---|---|
| **Thời gian phản hồi** | Nhanh (~60-70s) | Chậm hơn (~140-150s) |
| **Độ sâu thông tin** | Trung bình, mang tính tổng quát | Sâu, có phân tích và kiểm chứng |
| **Độ tin cậy** | Thấp hơn (dễ bị ảo giác) | Cao hơn (nhờ bước Analyst và Critic) |

*Chi tiết xem tại: `reports/benchmark_report.md`*

## 5. Failure Modes & Bài học kinh nghiệm
Trong quá trình triển khai, tôi đã xác định và khắc phục các vấn đề sau:
1. **Lỗi Encoding trên Windows:** Xử lý bằng cách ép kiểu UTF-8 cho console.
2. **Lỗi truy cập State:** Cấu trúc lại cách truy cập `ResearchState` để đảm bảo tính nhất quán giữa các agent.
3. **Tối ưu hóa Supervisor:** Điều chỉnh prompt để Supervisor đưa ra quyết định chính xác, tránh vòng lặp vô tận.

*Chi tiết xem tại: `reports/failure_modes.md`*

## 6. Hướng dẫn chạy hệ thống
1. **Khởi động Ollama:** `ollama run llama3`
2. **Chạy Multi-Agent:**
   ```bash
   $env:PYTHONPATH="src"; python -m multi_agent_research_lab.cli multi-agent --query "Câu hỏi của bạn"
   ```
3. **Chạy Benchmark:**
   ```bash
   $env:PYTHONPATH="src"; python -m multi_agent_research_lab.cli benchmark --query "Câu hỏi của bạn"
   ```
4. **Chạy Unit Tests:**
   ```bash
   $env:PYTHONPATH="src"; python -m pytest
   ```

---
**Học viên thực hiện:** Đoàn Thư Ánh
**Ngày hoàn thành:** 06/05/2026
