# Hỏi đáp về bài nộp Voice Agent Day 26

Nguồn: [Hướng dẫn nộp](../SUBMISSION.md), [quy định](../RULES.md), [checkpoints](../CHECKPOINTS.md), [rubric](../RUBRIC.md) và [hướng dẫn tuning](../docs/02-tuning.md).

## Trưởng nhóm có thể nộp LMS thay cả nhóm không?

Mỗi sinh viên tự nộp link repo lên LMS. Nếu làm nhóm, từng thành viên nộp cùng một đường dẫn.

## Video demo cần quay những tình huống nào?

Quay màn hình có tiếng trong một đến hai phút. Hãy hỏi một câu có trong tài liệu, hỏi một câu ngoài phạm vi rồi nói chen khi bot đang trả lời.

## Hạn nộp và thời gian gia hạn là khi nào?

Hạn nộp là 23 giờ 59 ngày làm lab theo giờ Việt Nam. Coach có thể gia hạn tối đa 48 giờ.

## Quyền xem video trên Google Drive đặt thế nào?

Tải video lên Google Drive và bật quyền xem cho bất kỳ ai có đường liên kết. Dán link tệp vào report/README.md rồi thử mở bằng cửa sổ ẩn danh.

## Nhóm được có bao nhiêu thành viên?

Bạn có thể làm cá nhân hoặc lập nhóm hai đến ba người. Cả nhóm dùng chung repo của trưởng nhóm.

## Tên repo cá nhân viết theo mẫu nào?

Tên bắt đầu bằng K5, lớp L3A hoặc L3B, Track3 và Day26. Tiếp theo là họ tên không dấu viết liền, MSSV và VoiceAgent. Dùng dấu gạch ngang để nối các phần.

## Khi nào cần điền TEAM.md?

Làm cá nhân thì bỏ trống file này. Bài nhóm cần ghi họ tên, MSSV, vai trò và phần việc từng người. Mỗi thành viên viết thêm phần cá nhân về việc đã làm, commit hoặc file chính và điều học được.

## FAQ trong knowledge base phải viết tối thiểu mấy mục?

File knowledge/faq.md cần ít nhất 15 mục. Mỗi mục có một heading cấp hai cho câu hỏi và phần trả lời ngay bên dưới.

## Bộ câu hỏi eval cần mấy câu ngoài phạm vi?

Bộ đánh giá cần ít nhất 15 câu, trong đó có ít nhất ba câu ngoài phạm vi. Với những câu đó, đặt trường expect thành null.

## Retrieval accuracy phải đạt ngưỡng nào?

Chạy voice-agent eval để đo tỉ lệ truy xuất đúng trên bộ câu hỏi. Ngưỡng yêu cầu là 80 phần trăm.

## Thí nghiệm tuning phải thử bao nhiêu cấu hình?

Thử ít nhất ba cấu hình. Mỗi cấu hình dùng lại cùng một bộ ít nhất năm câu và chỉ đổi một tham số mỗi lần so sánh.

## Đo latency của một lượt nói như thế nào?

Bắt đầu tính khi người dùng ngừng nói và dừng khi nghe tiếng đầu tiên của bot. Ghi độ trễ trung bình vào mục bốn của ARCHITECTURE.md.

## Khai báo sử dụng AI ghi ở đâu?

Ghi tên công cụ và phần việc có dùng AI vào report/README.md. Người nộp phải giải thích được phần mình nộp.

## Được đưa transcript hội thoại vào bài nộp thế nào?

Chỉ trích đoạn hội thoại cần thiết vào docs/EVALUATION.md. Xóa thông tin cá nhân trước khi đưa vào báo cáo.

## Điểm bonus phần nâng cao được tính thế nào?

Bonus tối đa mười điểm và tổng điểm sau khi cộng không vượt quá một trăm. Bài nâng cao cần có code, test mới và số liệu trước và sau.

## Kiểm tra bài trước khi nộp bằng lệnh nào?

Chạy ruff check, pytest và voice-agent submission-check theo hướng dẫn nộp bài. Kiểm tra thêm trạng thái CI trên GitHub và thử mở link video bằng cửa sổ ẩn danh.
