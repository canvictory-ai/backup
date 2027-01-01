---
type: "loop"
name: "Gom báo giá bán buôn mỗi 60 phút"
slug: "gom-bao-gia-ban-buon-moi-5-phut"
enabled: true
goal: "custom"
mode: "auto"
interval_min: 60
workspace: "vault"
tools_profile: "vault-safe"
quiet_hours: ""
max_runs_per_day: 0
owner_chat: "web:d1f5e50a26c14619bda7e05aed356023"
notify: false
updated: "2027-01-01"
agent: "cskh"
---

Mỗi lần chạy, đọc lịch sử nhóm Zalo “Báo giá BÁN BUÔN” (threadId 7112630328152180580, threadType 1) qua công cụ zalo__zalo_get_history. Chỉ lấy tin nhắn mới có nội dung báo giá/mức giá. Ghi lại nguyên văn nội dung hữu ích, người gửi, thời điểm và message ID vào bản nháp wiki/Báo giá bán buôn - chờ duyệt.md; trước khi thêm, đọc file hiện có và bỏ qua message ID đã lưu để không trùng. Không tự tính giá, không gộp các mức có biến thể/điều kiện khác nhau, không coi đây là giá chuẩn và không sửa nguồn Bang_gia_ban_buon.xlsx hoặc Bang_gia_ban_buon_tra_cuu.md. Mọi giá thu thập từ nhóm chỉ là ứng viên để chủ duyệt; không dùng để báo khách cho đến khi được duyệt và cập nhật vào Bảng giá bán buôn. Nếu nhóm không truy cập được hoặc lịch sử không có tin mới thì không bịa, không ghi thêm. Khi ID đã tồn tại, báo rõ “Không có nội dung báo giá mới được thêm hoặc sửa trong bản nháp”; không nói “không có file nào được sửa”, vì hệ thống có thể cập nhật nhật ký hoặc trạng thái lượt chạy. Chỉ mô tả những thay đổi nội dung thực tế; không coi việc hệ thống tự cập nhật log/trạng thái là lỗi của tác vụ.
