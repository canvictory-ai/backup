---
type: workflow
name: Nhập hàng rồi kiểm chứng
slug: nhap-hang-roi-kiem-chung
status: 'on'
group: Vận hành
description: Chuyển yêu cầu nhập hàng cho cộng sự Nhập hàng, rồi kiểm chứng độc lập trước khi trả kết quả.
steps:
  - agent: nhap-hang
    task: "Thực hiện yêu cầu nhập hàng hoặc trả hàng nhập của người dùng: {{input}}. Tổng hợp theo hồ sơ và tệp nguồn liên quan; nêu rõ dữ liệu đầu vào, phép tính, các giả định và đầu ra đã tạo. Cung cấp tệp và xác nhận công cụ đã dùng. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-21
---
Chạy yêu cầu nhập hàng qua cộng sự Nhập hàng, rồi chuyển đầu ra và bằng chứng cho Kiểm chứng công việc. Chỉ trả kết quả hoàn tất khi kiểm chứng đạt; nếu trượt, yêu cầu sửa theo phản hồi và kiểm tra lại một lần.