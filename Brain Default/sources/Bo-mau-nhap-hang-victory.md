---
type: source
source_kind: own-note
status: unprocessed
created: 2026-12-22
processed_at:
wiki_links: []
url:
---

# Bộ mẫu nhập hàng Victory

Các workbook tham chiếu hiện có trong `attachments/nhap-hang-victory/`:

- `DanhSachSanPham_Kiotviet_master.xlsx`: sheet `DanhSachSanPham_KV09122026-1707`, 4.304 hàng có dữ liệu; danh mục hàng KiotViet với loại hàng, nhóm, mã, tên và đơn vị.
- `MauFileNhapHang.xlsx`: sheet `PurchaseOrderTemplate`; cột: Mã hàng, Tên hàng, Đơn vị tính, Đơn giá, Giảm giá, Giảm giá (%), Số lượng.
- `MauFileTraHangNhap.xlsx`: sheet `PurchaseReturnTemplate`; cột: Mã hàng, Tên hàng, Đơn vị tính, Số lượng, Giá nhập, Giá trả lại, Giảm giá trả lại, Giảm giá trả lại (%).
- `MauFileSanPham.xlsx`: sheet `ProductTemplate`; 27 cột từ Loại hàng đến Bảo trì định kỳ. Workbook có 6 hàng dữ liệu, gồm hàng tiêu đề và các dòng ví dụ.

Giữ nguyên các workbook Excel làm mẫu thao tác. Khi lập file ngày mới, dùng tiêu đề/cấu trúc của workbook tương ứng, làm sạch dữ liệu cũ mẫu trước khi ghi. Master KiotViet là nguồn đối chiếu mã/tên/đơn vị; không suy diễn khi không khớp.
