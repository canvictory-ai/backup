---
type: workflow
name: Phân tích và dự báo rồi kiểm chứng
slug: phan-tich-du-bao-roi-kiem-chung
status: 'on'
group: AI
description: Chuyển yêu cầu phân tích, dự báo cho cộng sự chuyên môn, rồi kiểm chứng nguồn và kết luận.
steps:
  - agent: phan-tich---du-bao
    task: "Thực hiện yêu cầu phân tích hoặc dự báo của người dùng: {{input}}. Tìm và nêu nguồn cho các dữ kiện quan trọng, tách dữ kiện khỏi giả định và dự báo, ghi ngày truy cập khi dùng nguồn web, và cung cấp căn cứ cho kết luận. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-21
---
Chạy yêu cầu phân tích qua cộng sự Phân tích - Dự báo, rồi chuyển kết luận, nguồn và bằng chứng cho Kiểm chứng công việc. Chỉ trả kết quả hoàn tất khi kiểm chứng đạt; nếu trượt, yêu cầu sửa theo phản hồi và kiểm tra lại một lần.