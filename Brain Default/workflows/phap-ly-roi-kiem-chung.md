---
type: workflow
name: Pháp lý rồi kiểm chứng
slug: phap-ly-roi-kiem-chung
status: 'on'
group: Pháp lý
description: Chuyển yêu cầu pháp lý cho cộng sự Pháp lý - Luật, rồi kiểm chứng nguồn và nội dung.
steps:
  - agent: tro-ly-phap-ly-viet-nam
    task: "Thực hiện yêu cầu tra cứu, giải thích hoặc hệ thống hóa pháp luật Việt Nam: {{input}}. Dùng nguồn có thể kiểm chứng, ghi rõ số hiệu văn bản, điều khoản và tình trạng hiệu lực nếu xác định được; nêu phần chưa chắc cần xác minh. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-21
---
Chạy yêu cầu qua Pháp lý - Luật, rồi chuyển kết luận, nguồn và căn cứ cho Kiểm chứng công việc. Chỉ trả kết quả hoàn tất khi kiểm chứng đạt; nếu trượt, yêu cầu sửa theo phản hồi và kiểm tra lại một lần.