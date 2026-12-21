---
type: workflow
name: Điều phối rồi kiểm chứng
slug: dieu-phoi-roi-kiem-chung
status: 'on'
group: Điều phối
description: Chuyển yêu cầu tổng hợp và điều phối cho Phương sai vặt, rồi kiểm chứng trước khi báo cáo.
steps:
  - agent: phuong-sai-vat
    task: "Thực hiện yêu cầu tổng hợp, rà soát hoặc điều phối của người dùng: {{input}}. Phân biệt dữ kiện đã xác nhận với nhận định, kèm nguồn/bằng chứng cho kết luận và ghi rõ việc nào đã thực sự làm. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-21
---
Chạy yêu cầu qua Phương sai vặt, rồi chuyển đầu ra và căn cứ cho Kiểm chứng công việc. Chỉ trả kết quả hoàn tất khi kiểm chứng đạt; nếu trượt, yêu cầu sửa theo phản hồi và kiểm tra lại một lần.