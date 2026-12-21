---
type: workflow
name: Soạn hồ sơ rồi kiểm chứng
slug: soan-ho-so-roi-kiem-chung
status: 'on'
group: Văn bản
description: Chuyển yêu cầu hồ sơ cho cộng sự Hồ sơ - Hợp đồng, rồi kiểm chứng đầu ra trước khi trả.
steps:
  - agent: tro-ly-soan-thao-ho-so
    task: "Thực hiện yêu cầu soạn hoặc rà soát hồ sơ, hợp đồng, biên bản, phiếu xuất kho hay giấy tờ hành chính Victory: {{input}}. Dùng mẫu và thông tin đã cung cấp; nêu rõ trường còn thiếu hoặc giả định, cung cấp tệp đầu ra và căn cứ đối chiếu. Chưa viết báo cáo cuối cho người dùng."
    verify_agent: kiem-chung-cong-viec
    max_retries: 1
updated: 2026-12-21
---
Chạy yêu cầu qua Hồ sơ - Hợp đồng, rồi chuyển tệp và căn cứ cho Kiểm chứng công việc. Chỉ trả kết quả hoàn tất khi kiểm chứng đạt; nếu trượt, yêu cầu sửa theo phản hồi và kiểm tra lại một lần.