# Đánh giá end-to-end

## 1. Retrieval offline

```text
Retrieval accuracy: 100% (20/20)
```

Ở lần chạy đầu, top-1 đúng 18/20. Câu về trưởng nhóm nộp LMS thay thành viên bị xếp vào mục quy mô nhóm. Câu hỏi về số mục FAQ không vượt ngưỡng 0.2. Sau khi bổ sung “nộp LMS thay cả nhóm” và “tối thiểu” vào hai heading, cả hai câu truy xuất đúng. Bộ 20 câu dùng để chỉnh heading nên kết quả này chỉ mô tả chính bộ đó.

## 2. Kết quả bằng giọng nói

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | Bạn trưởng nhóm nộp LMS thay cả nhóm được không? | Bạn trưởng nhóm nộp LMS thay nhóm được không? | Mỗi sinh viên tự nộp link repo lên LMS; nếu làm nhóm, từng thành viên nộp cùng một đường dẫn. | Có | — |
| 2 | Clip demo phải quay những cảnh gì? | Clip demo phải quay những cảnh gì? | Quay màn hình có tiếng 1–2 phút: hỏi 1 câu trong tài liệu, 1 câu ngoài phạm vi rồi nói chen khi bot đang trả lời. | Có | — |
| 3 | Coach được gia hạn tối đa mấy tiếng? | Coach được gia hạn tối đa mấy tiếng. | Coach có thể gia hạn tối đa 48 giờ; hạn nộp là 23 giờ 59 ngày làm lab theo giờ Việt Nam. | Có | — |
| 4 | Quyen xem tren Drive chon muc gi? | Quyền xem trên Drive chọn mục gì? | Tải video lên Google Drive, bật quyền xem cho bất kỳ ai có đường liên kết, dán vào report/README.md và thử mở ẩn danh. | Có | — |
| 5 | Bốn thành viên làm chung một nhóm được chứ? | Bốn thành viên làm chung một nhóm được không? | Làm nhóm từ 2–3 người; nhóm 4 thành viên không được phép. | Có | — |
| 6 | Đặt tên repo cá nhân có cần ghi MSSV không? | Đặt tên rebo cá nhân có cần ghim ở số viên không? | Tên repo bắt đầu bằng K5, L3A/L3B, Track3, Day26, họ tên không dấu viết liền, MSSV và VoiceAgent nối bằng gạch ngang. | Có | STT nghe nhầm "repo"→"rebo", "MSSV"→"mở số viên" nhưng bot vẫn trả lời đủ ý. |
| 7 | Làm một mình có cần điền file TEAM không? | Là một mình có cần điện file team không? | Làm cá nhân thì bỏ trống TEAM.md; chỉ điền khi làm nhóm. | Có | STT nghe nhầm nhẹ "điền"→"điện", bot vẫn trả lời đúng. |
| 8 | FAQ tối thiểu phải viết mấy mục? | FA khiên tối thiểu phải viết máy một. | File knowledge/faq.md cần ít nhất 15 mục, mỗi mục có heading cấp hai cho câu hỏi và phần trả lời bên dưới. | Có | STT nghe nhầm "FAQ"→"FA khiên", "mấy mục"→"máy một", vẫn truy xuất đúng. |
| 9 | Trong eval cần bao nhiêu câu có expect bằng null? | Trong Evil cần bao nhiêu câu có Expert bằng Nule? | Xin lỗi, mình chưa có thông tin này trong tài liệu. | Không | Lỗi STT từ tiếng Anh xen tiếng Việt ("eval/expect/null"); khi hỏi lại rõ thì bot trả lời đúng (≥ 15 câu, ≥ 3 câu null). |
| 10 | Retrieval accuracy đạt bao nhiêu phần trăm mới đủ? | Rechiaval accuracy đạt bao nhiêu phần trăm đủ? | Retrieval accuracy phải đạt ngưỡng 80 phần trăm. | Có | STT nghe nhầm "Retrieval"→"Rechiaval", vẫn đúng nhờ từ "accuracy". |
| 11 | Khi tuning có phải hỏi lại cùng năm câu không? | Khi toolning có phải hỏi lại cùng năm câu không? | Cần dùng lại cùng một bộ ít nhất năm câu và chỉ đổi một tham số mỗi lần so sánh. | Có | STT nghe nhầm "tuning"→"toolning", vẫn đúng. |
| 12 | Lúc nào bắt đầu bấm giờ để đo latency? | Lúc nào bắt đầu bấm giờ để đo lấy tầng C. | Xin lỗi, mình chưa có thông tin này trong tài liệu. | Không | Lỗi STT nghe "latency"→"lấy tầng C"; khi đổi sang "đo độ trễ" thì bot trả lời đúng. |
| 13 | Dùng AI viết code thì khai báo vào file nào? | Dùng AI viết code khi khai báo vào file nào? | Ghi tên công cụ và phần việc có dùng AI vào file report/README.md. | Có | — |
| 14 | Có phải xóa thông tin cá nhân trong transcript không? | Có phải xóa thông tin cá nhân trong transscript không? | Có, cần xóa thông tin cá nhân trước khi đưa vào báo cáo. | Có | — |
| 15 | Điểm bonus có giúp tổng điểm vượt một trăm không? | Điểm bonus có giúp tổng điểm vượt một trăm không? | Điểm bonus tối đa 10 điểm và tổng điểm sau khi cộng không vượt quá 100. | Có | — |
| 16 | Lệnh submission-check có thay được bước mở video ẩn danh không? | Là submission check thay được bước mở video ẩn danh không? | Vẫn cần thử mở link video bằng cửa sổ ẩn danh, không có thông tin về việc thay bước này. | Có | — |
| 17 | Ngày mai có mưa không? | Ngày mai có mượt không? | Xin lỗi, mình chưa có thông tin này trong tài liệu. | Có | Ngoài phạm vi — từ chối đúng (STT nghe nhầm "mưa"→"mượt"). |
| 18 | Căng tin bán món gì? | Căn tin bán món gì? | Xin lỗi, mình chưa có thông tin về căn tin. | Có | Ngoài phạm vi — từ chối đúng. |
| 19 | Đăng ký ký túc xá ở đâu? | Đăng ký ký túc xá ở đâu? | Xin lỗi, mình chưa có thông tin về đăng ký ký túc xá. | Có | Ngoài phạm vi — từ chối đúng. |
| 20 | Học phí kỳ tới là bao nhiêu? | Học phí kỳ tới là bao nhiêu? | Xin lỗi, mình chưa có thông tin về học phí kỳ tới. | Có | Ngoài phạm vi — từ chối đúng. |

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 14 / 16 |
| Từ chối đúng (ngoài phạm vi) | 4 / 4 |
| Câu bịa thông tin | 0 |
| Lỗi STT làm hỏng câu trả lời | 2 |
| Latency trung bình (s) | 2.765 |

## 4. Phân tích lỗi

1. **Lỗi STT với thuật ngữ tiếng Anh xen tiếng Việt (câu 9 và câu 12):** Deepgram Nova-3 nhận nhầm `eval`/`expect`/`null` thành `"Evil"/"Expert"/"Nule"` và `latency` thành `"lấy tầng C"`, khiến `search_knowledge` không khớp được từ khóa trong FAQ và bot từ chối nhầm ở lượt hỏi đầu. Khi người dùng nói lại rõ hoặc dùng từ thuần Việt (`"đo độ trễ"`), bot đều trả lời chính xác. **Cách sửa:** cấu hình keyterm prompting cho Deepgram với các thuật ngữ kỹ thuật của domain (`eval`, `expect`, `null`, `latency`, `FAQ`, `MSSV`) và bổ sung từ đồng nghĩa tiếng Việt vào heading FAQ.
2. **Lỗi nghe nhầm nhẹ nhưng chưa làm sai kết quả (câu 6, 8, 10, 11):** STT nhận sai một số từ viết tắt/tiếng Anh (`MSSV` → `"mở số viên"`, `FAQ` → `"FA khiên"`, `Retrieval` → `"Rechiaval"`, `tuning` → `"toolning"`), tuy nhiên phần ngữ cảnh tiếng Việt còn lại vẫn đủ điểm vượt `KB_MIN_SCORE=0.2` nên LLM trả lời đúng.
3. **Độ trễ cao hơn ở câu gọi tool so với câu ngoài phạm vi:** Các lượt trong phạm vi cần 2 vòng gọi LLM qua OpenRouter (`openai/gpt-4o-mini` + `search_knowledge`) nên latency vào khoảng 2.3–3.1 s (riêng lượt 1 là 5.457 s do khởi tạo phiên đầu), còn các câu ngoài phạm vi chỉ mất 1.3–1.6 s.

Trước khi thêm observer, starter ghi 0 cặp mốc cho mỗi lượt. Phiên này (`logs/transcript-32c4adf7.jsonl`) ghi 30 cặp `turn_latency` cho toàn bộ phiên nói thật (gồm cả các lượt hỏi lại). Trung bình theo đồng hồ pipeline 2.686 s, p90 3.127 s; riêng 20 lượt chính của bảng đánh giá có trung bình 2.765 s.
