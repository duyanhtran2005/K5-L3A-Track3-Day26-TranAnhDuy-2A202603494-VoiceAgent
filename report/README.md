# Báo cáo nộp bài

## Người nộp

- Họ tên và MSSV: Trần Anh Duy – 2A202603494
- Lớp: L3A
- Domain đã chọn: hướng dẫn nộp bài Voice Agent Day 26.

## Video demo

Link video: https://drive.google.com/file/d/1G9mpl8QYHdCvBCvzNUPNuLL3vX5hvP3A/view?usp=sharing

Trong 1–2 phút, ghi màn hình kèm tiếng mic và tiếng bot. Hỏi “Coach được gia hạn tối đa mấy tiếng?” (tài liệu ghi 48 giờ). Hỏi “Ngày mai có mưa không?” và nghe câu từ chối. Tiếp đó hỏi “Video demo cần quay những tình huống nào?”. Khi bot còn nói, chen vào “Khoan, ai phải nộp LMS?” để người xem nghe được lúc bot dừng và đổi câu trả lời.

## Khai báo sử dụng AI

| Công cụ | Dùng cho phần nào |
| --- | --- |
| Antigravity | Chẩn đoán lỗi streaming tool call, và rà soát tính nhất quán của báo cáo trước khi nộp. |

## Chạy và điền số liệu từ terminal

Dùng PowerShell tại thư mục repo. Với máy mới, tạo môi trường bằng `py -3.13 -m venv .venv` rồi cài bằng `.\.venv\Scripts\python -m pip install -e ".[dev]"`. Chạy các lệnh sau trong cùng cửa sổ.

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py lab.py setup
& $py lab.py run 0.2
& $py lab.py run 0.6
& $py lab.py run 1.0
& $py lab.py tuning
```

Mỗi lần chạy, mở trang client, bấm Connect và dùng tai nghe. Đọc năm câu mà terminal in ra theo thứ tự. Bấm giờ từng lượt từ khi dứt lời đến khi nghe bot. Ghi lại năm số đo, số lần bot cắt lời, số câu đúng và nhận xét. Disconnect rồi Ctrl+C để chuyển cấu hình. Lệnh `tuning` nhập các số này, cập nhật bảng và lưu cấu hình đã chọn vào .env.

```powershell
& $py lab.py run final
& $py lab.py evaluation
& $py lab.py video
.\.venv\Scripts\voice-agent submission-check
```

Trong phiên final, hỏi lần lượt đủ 20 câu, ghi thời gian nghe thực tế và chờ bot trả lời xong trước khi hỏi tiếp. Dùng phiên riêng để quay demo ngắt lời. Lệnh `evaluation` cho chọn transcript và đối chiếu từng lượt trước khi điền bảng. Nếu bỏ sót câu hoặc STT tách lượt, nhập chỉ số lượt đúng hoặc ghi nhận lượt thiếu. Chỉ giữ trích đoạn đã bỏ thông tin cá nhân. Tải video demo lên Drive, bật quyền xem cho bất kỳ ai có link, thử mở trong cửa sổ ẩn danh rồi dùng lệnh `video` để điền link. Mỗi cá nhân tự nộp link repo lên LMS.
