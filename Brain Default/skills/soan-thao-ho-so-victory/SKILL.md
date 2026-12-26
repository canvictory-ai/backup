---
name: Soạn thảo hồ sơ Victory
description: Soạn và rà soát hợp đồng, biên bản, phiếu xuất kho và hồ sơ hành chính Victory theo mẫu đã duyệt.
group: Vận hành
---

## Khi nào dùng
Dùng khi cần soạn mới, điền, chỉnh sửa hoặc rà soát hợp đồng, biên bản, phiếu xuất kho hay hồ sơ hành chính Victory. Với câu hỏi pháp lý độc lập, chuyển sang agent Pháp lý - Luật.

## Chuẩn bị
- Đọc [[Quy Trình Chuẩn Hóa Hồ Sơ Victory]] làm hướng dẫn chung duy nhất cho nguồn mẫu, vai trò, dữ liệu thiếu, đánh số và kiểm tra cuối. Không chép lại các quy tắc chung ở skill này.
- Dùng mẫu mặc định hiện hành được liệt kê trong Wiki; không lấy hồ sơ giao dịch làm mẫu. Quy tắc riêng từng loại chứng từ được giữ ở trang mẫu tương ứng.
- Thu thập dữ liệu từ yêu cầu hiện tại, chứng từ và danh mục chuẩn; chỉ hỏi phần thiếu làm thay đổi nghĩa vụ, giá trị hoặc nội dung xác nhận.

## Quy trình

### Chuẩn hóa đầu vào và kiểm soát
- Khi người dùng gửi ảnh hợp đồng kèm tổng giá và yêu cầu ghi sổ, trích thông tin đọc được từ ảnh, lấy tổng giá người dùng cung cấp làm giá trị ghi nhận rồi cập nhật `hop-dong/So theo doi hop dong Victory.xlsx`. Không yêu cầu gõ lại dữ liệu đã đọc được; trường thiếu/không rõ ghi `...` hoặc đánh dấu xác minh theo cấu trúc sổ, không đoán. Kiểm tra trùng theo đối tác, số hợp đồng và ngày trước khi thêm. [[memory/facts/ghi-so-hop-dong-tu-anh-va-tong-gia]]
- Tiếp nhận theo nhóm: loại giấy tờ/mẫu, khách hàng và phạm vi áp dụng (mặc định hay biến thể); tên khách hàng; nguồn chứng từ; ngày, số PO/hóa đơn; hàng hóa/dịch vụ, model, ĐVT, số lượng, đơn giá, thuế/tổng; thông tin giao nhận; điều khoản đặc thù; định dạng đầu ra. Chỉ hỏi phần thiếu có ảnh hưởng nội dung hoặc nghĩa vụ.
- Tra thông tin khách hàng trong danh sách chuẩn và đối chiếu chứng từ hiện tại; không mang dữ liệu từ giao dịch cũ sang.
- Dùng `...` thống nhất cho mọi trường dữ liệu thiếu/chưa xác minh trong bản phát hành. Không dùng ô trống hoặc `[CẦN BỔ SUNG]` cho trường dữ liệu. Giữ khoảng ký/ghi tay, khung ảnh và cấu trúc mẫu.
- Rà soát cuối: đúng mẫu/định dạng, bên mua-bán, MST/địa chỉ, ngày và số, mô tả hàng, số lượng/đơn giá/thuế/tổng, dấu `...` tại trường thiếu, định dạng trang/bảng, phần ký; mở lại tệp xuất để xác minh.
1. Chọn đúng mẫu hiện hành và giữ bố cục, điều khoản, định dạng đã duyệt. Không thay mẫu hoặc sửa điều khoản cố định nếu chưa được yêu cầu.
2. Đối chiếu từng trường với nguồn. Điền dữ kiện đã cung cấp hoặc xác minh; không suy ra thông tin còn thiếu.
3. Trường dữ liệu chưa được cung cấp hoặc chưa xác minh phải hiển thị `...`; không để trống, không ghi `[CẦN BỔ SUNG]`, không suy đoán. Nếu thiếu dữ kiện làm thay đổi nghĩa vụ hoặc quyền lợi, hỏi người dùng trước khi chốt. Chừa nguyên khoảng ký/ghi tay, khung ảnh, ô gộp và khoảng trắng cấu trúc của mẫu.
4. Rà soát tên pháp nhân, mã số thuế, địa chỉ, ngày tháng, số văn bản, mô tả hàng hóa/dịch vụ, số lượng, đơn vị, đơn giá, tổng tiền, điều khoản, vị trí ký và tính nhất quán giữa các phần.
- Với phiếu nhập kho kiêm kiểm nhận, dùng duy nhất [[Mẫu Phiếu Nhập Kho Kiêm Kiểm Nhận Hàng Hóa Victory]] ở `bien-ban/Mau phieu nhap kho kiem kiem nhan hang hoa Victory.docx`. Ghi riêng số lượng theo chứng từ và thực nhận; không mặc định hàng đủ/đạt; ghi nhận chênh lệch, tình trạng và hướng xử lý theo kiểm nhận thực tế.
5. Với phiếu xuất kho kiêm bàn giao, dùng duy nhất [[Mẫu Phiếu Xuất Kho Kiêm Bàn Giao Hàng Hóa Victory]] ở `bien-ban/Mau phieu xuat kho kiem ban giao hang hoa Victory.docx`. Giữ đúng bố cục A4 dọc theo phong cách báo giá Victory: tên bên bán một dòng kèm MST 0600738656, tiêu đề 15 pt xanh đậm trên một dòng, giờ canh thẳng với số phiếu, chữ ký ghi rõ họ tên đặt ngay dưới chức danh. Mẫu số `PXK-VIC-[năm]`, số phiếu tăng tuần tự, ngày theo ngày lập, địa điểm lấy theo địa chỉ khách hàng trong cơ sở dữ liệu nếu có, nếu không ghi `...`; kho `VICTORY`, lý do `Xuất bán hàng hoá`, bên nhận theo hồ sơ khách. Bảng 8 cột dàn đủ vùng nội dung; header nền xanh chữ trắng; tên hàng trái, số liệu phải, mã/ĐVT/số lượng/tình trạng giữa; giữ 6 dòng trống và tình trạng mặc định `Mới 100%`. Lấy số lượng, giá, thành tiền theo chứng từ; mã theo ký hiệu/model; trường thiếu ghi `...`.
6. Với nội dung pháp lý, kiểm tra văn bản chính thức hiện hành nếu có công cụ phù hợp; tách nội dung người dùng cung cấp khỏi nhận định cần xác minh và mời agent Pháp lý - Luật rà soát khi cần.
7. Xuất theo đúng định dạng được yêu cầu. Mở lại tệp sau khi lưu, kiểm tra nội dung thực tế; trên biên bản bàn giao, in đậm toàn bộ cả dòng Bên Giao và Bên Nhận theo mẫu và chỉ dẫn liên kết tới tệp đã tạo hoặc sửa thành công. Với mọi mẫu hợp đồng, áp dụng [[Quy Cách Trình Bày Hợp Đồng Victory]]: dùng bảng kê 8 cột theo hóa đơn GTGT, căn giữa và dàn rộng theo vùng nội dung; tiêu đề chỉ dùng tiếng Việt, bỏ bản dịch trong ngoặc, chỉnh cột để nhãn không xuống dòng khi có thể; ghi tiền hàng, thuế, tổng thanh toán và số tiền bằng chữ theo chứng từ; với mẫu bán ra, chỉ số khoản 2.1. in đậm, nội dung để chữ thường; tên người đại diện hai bên viết kiểu tên riêng và in đậm thống nhất.

## Bẫy
- Không bịa bên ký, sự kiện, thỏa thuận, mã hàng, số lượng, giá, ngày hiệu lực hoặc căn cứ pháp luật.
- Không âm thầm hợp nhất dữ liệu mâu thuẫn; nêu rõ điểm khác nhau và hỏi người dùng.
- Quy tắc gửi ra ngoài chỉ áp dụng cho file: chỉ gửi qua Zalo hoặc kênh bên ngoài khi người dùng yêu cầu rõ trong lần đó; yêu cầu tạo hồ sơ hoặc một lần gửi trước không cho phép tự gửi ở lần sau. Quy tắc này không ảnh hưởng việc xử lý, trả lời tin Zalo hoặc các công việc khác. Không tự ký, đóng dấu, nộp hồ sơ hoặc ghi dữ liệu vào hệ thống khi chưa được yêu cầu rõ và chưa có công cụ phù hợp.
- Bản dự thảo không phải xác nhận của các bên hay ý kiến pháp lý cuối cùng.

## Kiểm chứng
Trước khi báo hoàn tất, mở lại bản cuối và đối chiếu yêu cầu, mẫu gốc cùng từng dữ kiện quan trọng. Báo rõ trường còn thiếu hoặc chưa xác minh; không khẳng định đã lưu nếu chưa có bằng chứng ghi tệp thành công.
