---
type: wiki
status: active
tags: [wiki, Victory, inventory, supplier-returns]
created: 2026-12-14
updated: 2026-12-14
source: [[MauFileTraHangNhap]]
---

# Mẫu phiếu trả hàng nhập Victory

Mẫu Excel do người dùng cung cấp lưu tại `attachments/nhap-hang-victory/MauFileTraHangNhap.xlsx`; cấu trúc gốc có các cột Mã hàng, Tên hàng, Đơn vị tính, Số lượng, Giá nhập, Giá trả lại, Giảm giá trả lại, Giảm giá trả lại (%). Không đổi thứ tự/cách đặt tên các cột khi tạo workbook trả hàng. [[MauFileTraHangNhap]]

Cuối ngày, nếu ảnh/file trong nhóm Nhập hàng VICTORY có chứng từ trả hàng nhà cung cấp, tạo file trả hàng riêng theo nhà cung cấp bằng cách sao chép mẫu này. Tách file trả hàng khỏi file nhập hàng. Dùng cùng quy tắc nhận diện nhà cung cấp, ngày gửi, đối chiếu mã KiotViet, alias đã xác nhận, VAT và mã HH.AI như quy trình phiếu nhập. Nếu có hàng/mã chưa có trong KiotViet/master, cập nhật master và danh sách sản phẩm mới của ngày đó. [[Đối chiếu và báo cáo phiếu nhập nhà cung cấp]]

Với các trường giá: cột Giá trả lại phải lấy đúng mức giá thể hiện trên ảnh/file phiếu trả được gửi trong nhóm Nhập hàng VICTORY; không thay bằng giá ở phiếu nhập gốc. Cột Giá nhập lấy từ ảnh/file phiếu trả nếu có ghi, nếu không thì chỉ lấy từ phiếu nhập gốc khi cần và có chứng từ đối chiếu. Nếu ảnh tách riêng tiền hàng và VAT, áp dụng quy tắc giá gồm VAT đã thống nhất; không cộng thuế hai lần. Chỉ điền chiết khấu nếu được nêu rõ trên chứng từ. KiotViet mô tả trường nhập Excel gồm mã hàng, tên, giá trả lại, số lượng trả; khi trả theo phiếu nhập, giá trả lại mặc định bằng giá nhập và có thể điều chỉnh nếu số tiền trả khác. [[Hướng dẫn KiotViet tạo phiếu trả hàng nhập]]
