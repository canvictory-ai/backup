---
type: workflow
name: Lập báo giá rồi kiểm chứng
slug: lap-bao-gia-roi-kiem-chung
status: 'on'
group: Bán hàng
description: Chuyển yêu cầu báo giá cho Lập Báo Giá, rồi kiểm chứng độc lập trước khi trả kết quả.
steps:
  - agent: nhan-vien-sales-bao-gia
    task: "Thực hiện yêu cầu báo giá của người dùng: {{input}}. Đối chiếu hồ sơ, bảng giá và mẫu liên quan; tạo hoặc cập nhật đầu ra theo yêu cầu. Cung cấp tệp đầu ra, nguồn dữ liệu, phép tính và xác nhận công cụ đã dùng. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-21
---
Chạy yêu cầu báo giá qua Lập Báo Giá, rồi chuyển đầu ra và bằng chứng cho Kiểm chứng công việc. Chỉ trả kết quả hoàn tất khi bước kiểm chứng đạt; nếu trượt, yêu cầu sửa theo phản hồi và kiểm tra lại một lần.