---
type: wiki
status: active
tags: [wiki, Victory, product-catalog, inventory-codes]
created: 2026-12-09
updated: 2026-12-09
source: [[Danh sách sản phẩm và mã hàng KiotViet]]
aliases: [danh mục mã hàng Victory, catalog KiotViet]
---

# Danh mục mã hàng Victory

Trang này là điểm tra cứu mã nội bộ khi đối chiếu phiếu bán/giao hàng của nhà cung cấp với danh mục KiotViet của Victory. Bản nhập ban đầu có 4.245 dòng hàng với các cột Loại hàng, Nhóm hàng(3 Cấp), Mã hàng, Mã vạch, Tên hàng và ĐVT; tất cả 4.245 mã trong bản nhập đều khác nhau. [[Danh sách sản phẩm và mã hàng KiotViet]]

Bản nguồn nguyên trạng được lưu tại [[Danh sách sản phẩm và mã hàng KiotViet]]. Bản làm việc để quản lý mã mới nằm tại `attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx`; khi thêm mã mới, chỉ cập nhật bản làm việc, không sửa bản nguồn. Thực tế tính đến 2026-12-09, sau khi hợp nhất một dòng trùng về mã SP002286, bản làm việc có 4.247 sản phẩm với mã duy nhất. [[Danh sách sản phẩm và mã hàng KiotViet]]

## Quy tắc đối chiếu

1. Tìm ứng viên trong toàn bộ master, không chỉ tìm tên trùng nguyên văn. So mã hàng/barcode trước, sau đó hãng, model cốt lõi, các mã model nêu trong tên, thông số phân biệt, đơn vị/thuộc tính, tên gọi và mã nhà cung cấp. Chuẩn hóa hoa/thường, dấu, dấu câu, dấu gạch và khoảng trắng; không bỏ qua khác biệt model hay thông số quan trọng. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
2. Nếu mã/barcode trùng, hoặc hãng và model cốt lõi trùng và phần khác chỉ là cách viết/tên tương thích bổ sung, dùng mã và tên canonical của công ty. Chủ xác nhận vỏ Xigmatek XA20/XG20 và cách ghi XA20/XG20/XA22 là cùng mặt hàng, dùng SP002286. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
3. Không gộp khác biệt thực chất như model/generation, dung lượng, kích thước, kết nối, chuẩn, phiên bản, khu vực hoặc thuộc tính. Nếu có nhiều ứng viên hoặc khác biệt chưa rõ, hỏi chủ trước khi cấp mã mới. [[Quy tắc đối chiếu mã hàng phiếu nhập]]
4. Trước khi kết luận không khớp, đối chiếu danh sách hàng mới nhất do chủ xuất từ KiotViet và đã cập nhật vào master. Nếu vẫn không khớp, giữ mã/tên nhà cung cấp; nếu phiếu không có mã, cấp mã duy nhất theo dạng HH.AI.<số tăng dần> và thêm hàng vào bản làm việc. [[Quy tắc đối chiếu mã hàng phiếu nhập]]

## Mã AI đã cấp

- `HH.AI.0001` — Keyboard Lenovo YOGA slim 7-13ACN05. Danh mục gốc có `SP019160` cho Lenovo Yoga Slim 7 12ACN05, khác số model; vì phiếu Trường An ghi 13ACN05 và không có mã nhà cung cấp, mã mới được cấp riêng. [[Danh sách sản phẩm và mã hàng KiotViet]] [[attachments/nhap-hang-victory/Laptop Truong An.xlsx]] [[Quy tắc đối chiếu mã hàng phiếu nhập]]

## Sản phẩm mới đã bổ sung

Mặt hàng mới chưa có mã trong danh mục gốc đã được thêm vào master cùng workbook nhập sản phẩm. Mã lấy từ phiếu nhà cung cấp hoặc cấp theo quy tắc HH.AI; đơn vị để trống khi phiếu không ghi. Dòng vỏ Xigmatek ghi thêm XA22 đã được hợp nhất về mã có sẵn SP002286 theo xác nhận của chủ. [[attachments/nhap-hang-victory/Cong ty TNHH Khanh Toan.xlsx]] [[attachments/nhap-hang-victory/Laptop Truong An.xlsx]]

- `HH.AI.0001` — Keyboard Lenovo YOGA slim 7-13ACN05 — ĐVT chưa có trên phiếu.
- `Nguon_Xigmatek_Nexx350` — Nguồn máy tính Xigmatek X - Power III Nexx 350 (250W,230v) — Chiếc.

## File làm việc

- Bản nguồn đã nhập: [[Danh sách sản phẩm và mã hàng KiotViet]]
- Danh mục làm việc có thể cập nhật mã mới: `attachments/nhap-hang-victory/DanhSachSanPham_Kiotviet_master.xlsx`
- Workbook tích lũy sản phẩm mới: `attachments/nhap-hang-victory/MauFileSanPham.xlsx`. Với mỗi dòng hàng mới, mặc định Loại hàng = Hàng hóa, Nhóm hàng(3 Cấp) = Vật tư, Giá bán = 0, Tồn kho = 0; đồng thời điền Mã hàng, Tên hàng và ĐVT. Các cột còn lại để trống.
- Mẫu Excel trống được lưu tại `attachments/nhap-hang-victory/MauFileSanPham_template.xlsx`.
- Các file phiếu theo nhà cung cấp nằm trong `attachments/nhap-hang-victory/`.
