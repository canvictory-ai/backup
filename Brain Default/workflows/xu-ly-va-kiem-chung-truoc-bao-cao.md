---
type: workflow
name: Xử lý và kiểm chứng trước khi báo cáo
slug: xu-ly-va-kiem-chung-truoc-bao-cao
status: 'on'
group: Vận hành
description: Thực hiện yêu cầu qua Javis Core, sau đó để cộng sự kiểm chứng độc lập trước khi trả kết quả. Dùng khi cần kiểm chứng trước báo cáo.
steps:
  - agent: javis-core
    task: "Thực hiện yêu cầu của người dùng: {{input}}. Lưu lại kết quả, bằng chứng, tệp đã tạo/sửa và xác nhận công cụ để bước kiểm chứng có thể đối chiếu. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-20
---
Nhận yêu cầu qua workflow, thực hiện bằng Javis Core rồi kiểm chứng độc lập trước khi báo cáo. Nếu yêu cầu chỉ định một cộng sự chuyên môn, Javis Core phải chuyển đúng yêu cầu và bằng chứng đầu vào cho cộng sự đó, rồi thu nhận đầu ra và bằng chứng để verifier đối chiếu. Nếu kiểm chứng trượt, sửa theo danh sách required_fixes và kiểm tra lại một lần. Nếu vẫn trượt hoặc thiếu bằng chứng, dừng trạng thái hoàn tất và báo rõ phần đã làm, lỗi còn lại và điều cần xác minh. Không được báo thành công khi verifier trả pass=false.
