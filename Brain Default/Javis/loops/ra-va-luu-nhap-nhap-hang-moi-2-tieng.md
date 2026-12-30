---
type: loop
name: Rà và lưu nháp nhập hàng mỗi 2 tiếng
slug: ra-va-luu-nhap-nhap-hang-moi-2-tieng
enabled: true
goal: custom
mode: auto
interval_min: 120
workspace: vault
tools_profile: vault-safe
quiet_hours: ''
max_runs_per_day: 0
owner_chat: web:d5d5035e09ef4060a45464514e6a93cb
notify: true
updated: '2026-12-30'
origin_chat: web:d5d5035e09ef4060a45464514e6a93cb
agent: nhap-hang-ncc
---

Rà nhóm Nhập hàng VICTORY trong ngày theo giờ Việt Nam. Bỏ qua ảnh thu hồi. Đọc ảnh mới, cập nhật bản nháp nội bộ theo ngày và giữ ID ảnh, nhà cung cấp, dòng hàng, tổng và trạng thái xử lý để không tính trùng. Không gửi báo cáo hoặc ZIP trong lượt nháp; lượt 18:30 sẽ rà toàn bộ và chốt gửi theo workflow nhap-hang-ncc.
