# Voice Agent Architecture Record

## 1. System overview

Trợ lý nộp bài Day 26 phục vụ học viên L3A và L3B đang chuẩn bị repo, video và báo cáo. Nội dung tra cứu lấy từ quy định của chính bài lab.

```text
Mic → SmallWebRTC → STT → user aggregator (Silero VAD, kết thúc lượt)
                              ↓
                        LLM ↔ search_knowledge ↔ knowledge/faq.md
                              ↓
Loa ← SmallWebRTC ← TTS ← câu trả lời
```

Aggregator phía người dùng và phía trợ lý ghi lời thoại theo phiên vào `logs/transcript-*.jsonl`. Khi bot đang nói, người dùng có thể nói chen để chuyển sang câu hỏi mới.

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| STT | Deepgram `nova-3` | `vi` | Nhận dạng tiếng Việt streaming độ trễ thấp và giữ bản nghe được để kiểm tra tên file, thuật ngữ. |
| LLM | OpenRouter `openai/gpt-4o-mini` | temperature 0.3, tối đa 300 token | Rẻ gần 3 lần `gpt-4.1-mini` ($0.15/$0.60 mỗi 1M token), hỗ trợ tiếng Việt mượt và gọi tool `search_knowledge` ổn định theo chuẩn OpenAI. |
| TTS | Cartesia Sonic (mặc định Pipecat) | voice UUID `a0e99841-438c-4a64-b679-ae501e7d6091`, `vi` | Phát tiếng Việt streaming độ trễ thấp, giữ cùng một giọng trong toàn bộ các lần đo. |
| VAD / turn-taking | Silero và bộ kết thúc lượt của Pipecat | confidence 0.7, cho ngắt lời | So sánh thời gian chờ im lặng ở mục 4. |
| Knowledge base | 16 mục từ hướng dẫn nộp, checkpoints, quy định, rubric và hướng dẫn tuning | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` | Top-3 cung cấp ngữ cảnh. Ngưỡng 0.2 vẫn tìm được mục video khi học viên gọi là “clip demo”. |

## 3. Grounding và an toàn

Với câu hỏi kiến thức, prompt yêu cầu LLM gọi `search_knowledge`. Tool bỏ dấu, so khớp cụm một và hai âm tiết, rồi xếp hạng theo IDF. Từ khớp trong tiêu đề có trọng số 1, trong phần trả lời là 0.6. Nếu tool trả `found=false`, bot nói tài liệu chưa có thông tin. Nếu tìm được mục liên quan nhưng thiếu chi tiết cần hỏi, bot cũng phải nêu giới hạn đó. Câu mơ hồ cần một câu hỏi làm rõ.

Log lưu văn bản STT, lời bot và các mốc đo. File cấu hình chứa key và transcript gốc nằm ngoài Git. Khi đưa trích đoạn vào báo cáo, người nộp rà lại thông tin cá nhân.

## 4. Thí nghiệm tuning

Mỗi phiên hỏi lần lượt câu 1, 2, 3, 8 và 17 trong bộ eval. Chỉ đổi `VAD_STOP_SECS`. Bấm giờ từ lúc dứt lời đến khi **nghe** âm đầu của bot. Đếm riêng số lần bot cắt lời người đang hỏi. Observer của bài C bắt đầu muộn hơn, khi Pipecat đã xác nhận hết lượt. Số đo của observer không bao gồm toàn bộ thời gian VAD chờ im lặng hay độ trễ phát tại trình duyệt.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | VAD 0.2 s | 2.302 | 0 | 5/5 | phản hồi nhanh, STT nghe nhầm nhẹ "Coach"→"Code" và "mưa"→"mua" nhưng bot vẫn hiểu và xử lý đúng |
| 1 | VAD 0.6 s | 2.178 | 0 | 4/5 | Câu 1 STT nghe "chữ nhóm" nên bot từ chối sai (false refusal). 4 câu sau đều đúng, nghe chuẩn chữ "Coach". |
| 2 | VAD 1.0 s | 2.268 | 0 | 5/5 | Câu 1 trả lời đầy đủ và sát FAQ nhất, câu 5 nghe chuẩn "Ngày mai có mưa không?", chờ im lặng lâu hơn nhưng chắc chắn không cắt lời. |

Chọn VAD 0.2 s. VAD 0.2 s đạt độ đúng 5/5 tương đương 1.0 s (cao hơn 0.6 s là 4/5 do câu 1 bị lỗi STT) và không gây cắt lời khi đọc câu hỏi ngắn. Dù latency trung bình giữa ba phiên đều dao động quanh 2.18–2.30 s (do biến động mạng và 2 vòng gọi LLM qua OpenRouter chiếm phần lớn tổng thời gian), ngưỡng 0.2 s giúp giảm thời gian chờ im lặng sau khi dứt lời nên phản hồi tự nhiên nhất.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | Từ chối lịch sự, gợi ý hỏi về bài nộp. | Offline trả về rỗng cho 4/4 câu. Đối chiếu lời bot ở bảng E2E. |
| STT nghe sai / câu mơ hồ | Hỏi lại nếu thiếu dữ kiện để tra. | Prompt có quy tắc hỏi lại. |
| Người dùng ngắt lời | Dừng phát và xử lý lượt mới. | Kiểm tra bằng video demo. |
| Provider lỗi 401/429/timeout | Dùng `check --online` để phân biệt lỗi key, quota và kết nối. | Starter có kiểm tra trước phiên. |
| Người dùng im lặng lâu | Chờ lượt mới trong phiên đang kết nối. | Pipeline không cài lời nhắc khi im lặng. |

## 6. Reproducibility

Môi trường offline đã chạy: Windows, Python 3.13.0, pipecat-ai 1.18.0. Từ thư mục repo, chạy `voice-agent eval`, `ruff check .` và `pytest -q`. Với môi trường mới, cài `python -m pip install -e ".[dev]"`. Dùng `voice-agent run` cho mỗi phiên, mở `http://localhost:7860/client` và cho phép micro.

Observer lấy hai mốc trên cùng đồng hồ pipeline, chỉ nhận lần phát đầu theo chiều downstream. Lời chào không có cặp mốc nên được bỏ qua. Lệnh `voice-agent latency "logs/transcript-*.jsonl"` báo số cặp, trung bình và p90 theo thứ hạng gần nhất.
Môi trường đo giọng nói: Tai nghe có mic, laptop Windows, Wi-Fi local
