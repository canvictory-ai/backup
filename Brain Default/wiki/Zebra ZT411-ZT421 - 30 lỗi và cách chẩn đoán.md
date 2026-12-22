---
type: wiki
status: active
tags: [wiki, máy-in, zebra, mã-lỗi]
created: 2026-12-07
updated: 2026-12-07
source: [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
---

# Zebra ZT411-ZT421 - 30 lỗi và cách chẩn đoán

Phạm vi: Zebra ZT411/ZT421 Industrial Printer User Guide, bản phát hành được Zebra đăng ngày 2026-12-03. Các mục là dấu hiệu, nguyên nhân khả dĩ và bước theo hướng dẫn hãng; mã/triệu chứng không thay cho kiểm tra thiết bị thực tế. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Cảnh báo và lỗi trên bảng điều khiển

1. **Head Open:** đầu in chưa đóng hoàn toàn; đóng hẳn. Nếu cảm biến vẫn báo khi đã đóng, cần kỹ thuật viên kiểm tra cảm biến. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
2. **Media Out do hết hoặc lắp sai giấy nhãn:** nạp lại đúng chiều theo hướng dẫn. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
3. **Media Out do cảm biến giấy lệch:** kiểm tra vị trí cảm biến media phù hợp khổ giấy. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
4. **Media Out do đặt sai loại media:** chọn media liên tục hay nhãn rời cho đúng loại đang nạp rồi hiệu chuẩn. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
5. **Paper Jam:** kiểm tra đường giấy, gỡ giấy/vật liệu mắc có thể tiếp cận; xem giấy nhãn có quấn quanh trục platen không. Gỡ nhẹ, làm sạch keo theo quy trình vệ sinh hãng. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
6. **Ribbon Out do chưa nạp hoặc nạp sai ribbon ở Thermal Transfer:** nạp đúng đường ribbon rồi hiệu chuẩn cảm biến ribbon/media. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
7. **Ribbon Out dù ribbon đã nạp:** ribbon sensor có thể chưa nhận hoặc bị media che; kiểm tra đường ribbon dưới đầu in rồi hiệu chuẩn. Khôi phục mặc định có thể làm mất cấu hình, chỉ dùng sau khi lưu thông số và được cho phép. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
8. **Ribbon Out khi dùng Direct Thermal:** máy có thể đang đặt Thermal Transfer; đổi Print Type sang Direct Thermal theo menu máy/driver. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
9. **Ribbon In:** ribbon đang lắp nhưng máy đặt Direct Thermal; tháo ribbon nếu media là direct thermal. Nếu cần thermal transfer, chọn đúng chế độ media. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
10. **Head Identification Failed:** đầu in thay thế không phải linh kiện Zebra chính hãng hoặc đầu in có lỗi; tắt/bật một lần, nếu lặp lại chuyển kỹ thuật/đơn vị dịch vụ. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
11. **Head Element Out:** một phần tử nhiệt đầu in không hoạt động; nếu vệt trắng ảnh hưởng nội dung/đọc mã vạch thì thay đầu in qua kỹ thuật viên. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
12. **Replace Printhead:** đầu in gần hết tuổi thọ; lên kế hoạch thay bằng linh kiện đúng model. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
13. **Head Maintenance Needed:** cần vệ sinh đầu in và trục platen theo quy trình; tắt máy và để đầu in nguội trước khi chạm. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
14. **Head Over Temp:** đầu in quá nóng; chờ nguội, máy sẽ tự tiếp tục khi nhiệt độ về ngưỡng. Nếu tái diễn, xem vị trí đặt máy và giảm tốc độ in. Có nguy cơ bỏng, không chạm đầu in nóng. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
15. **Head Under Temp:** để máy đạt nhiệt độ hoạt động; nếu môi trường quá lạnh, chuyển tới vị trí ấm hơn và để máy ấm tự nhiên. Tránh thay đổi nhiệt độ đột ngột gây ngưng tụ. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
16. **Head Thermistor Fault hoặc thông báo nhiệt luân phiên:** dây dữ liệu đầu in lỏng hoặc thermistor lỗi là các khả năng trong guide; để nguội và chuyển kỹ thuật, không tự tháo cụm đầu in. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
17. **Cutter Error:** lưỡi dao sắc hoặc kẹt vật liệu; tắt máy, rút điện rồi chỉ kiểm tra mảnh vụn theo hướng dẫn bảo trì. Không chạm lưỡi bằng tay; linerless cutter có quy trình riêng. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
18. **Out of Memory Storing:** bộ nhớ thiếu cho tác vụ; thu gọn định dạng nhãn/tham số hoặc đặt print width sát chiều rộng nhãn thực, kiểm tra thiết bị đích được khai báo có sẵn. Nếu còn lỗi, gọi kỹ thuật. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Chất lượng và căn chỉnh bản in

19. **Mã vạch in ra không quét được:** in test/wizard, điều chỉnh darkness ở mức thấp nhất còn rõ hoặc giảm tốc độ; kiểm tra áp lực đầu in. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
20. **Không đủ khoảng trắng quanh mã vạch:** để tối thiểu 3,2 mm giữa mã vạch với vùng in khác và mép nhãn. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
21. **Nhãn in quá nhỏ/quá lớn:** kiểm tra đúng driver và cài đặt phần mềm/kết nối trước khi cài lại driver. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
22. **Vết bẩn/smudging:** media hoặc ribbon có thể không phù hợp tốc độ cao; dùng vật tư phù hợp, thử tốc độ thấp hơn và vệ sinh đầu in/platen. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
23. **Nhãn dày in kém:** giảm áp lực đầu in tới mức thấp nhất vẫn đạt chất lượng. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
24. **Bản in nhạt hoặc đậm toàn nhãn:** kiểm tra tốc độ, darkness và độ tương thích media/ribbon; in test, chỉnh từ từ và kiểm tra kết quả. Darkness quá cao làm giảm rõ nét, cháy ribbon và mòn đầu in. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
25. **Một bên nhãn đậm/nhạt hơn:** áp lực đầu in không đều; chỉnh toggle/áp lực đúng quy trình model. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
26. **Chữ bị lỗi do font phóng to:** kiểm tra định dạng nhãn và xác nhận font có hỗ trợ scale. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
27. **Vệt trắng dài lặp lại qua nhiều nhãn:** có thể hỏng phần tử in; cần kỹ thuật viên kiểm tra/thay đầu in. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
28. **Nhãn lệch bước, bỏ nhãn hoặc trôi dọc:** kiểm tra media guides, loại media (gap/notch, continuous hoặc mark), cách nạp; vệ sinh platen và hiệu chuẩn cảm biến. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Ribbon và kết nối

29. **Ribbon nhăn, đứt hoặc chảy:** ribbon có thể nạp sai, mặt phủ sai hoặc darkness/nhiệt cao; nạp đúng chiều, xác nhận đúng ribbon, in test, giảm darkness/tốc độ và vệ sinh đầu in. Nếu vẫn nhăn, kiểm tra áp lực đầu in và chuyển kỹ thuật khi cơ cấu lắp lệch. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
30. **Không in dù gửi job / lỗi kết nối LAN:** nếu DATA không nháy, kiểm tra driver và tham số giao tiếp; nếu DATA nháy nhưng không in, đối chiếu prefix/delimiter và nội dung ZPL. Với LAN, kiểm tra hai đầu cáp và Wired IP Protocol đúng DHCP/mạng; chỉ đặt IP tĩnh khi đã có IP/subnet/gateway do quản trị mạng cấp. In nhãn cấu hình để nghiệm thu. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Mức độ xác minh

Độ xác minh cao cho ý nghĩa cảnh báo và bước xử lý được nêu trong User Guide chính hãng đúng nhóm model ZT411/ZT421; chưa xác minh trực tiếp trên máy khách. Phần RFID tùy chọn, biến thể đầu in, firmware, media và giao diện có thể làm thay đổi triệu chứng; cần đối chiếu đúng cấu hình thiết bị trước khi thao tác. Không mở đầu in, cắt, hay khôi phục cài đặt nếu chưa xác nhận an toàn và backup cấu hình. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

Liên quan: [[Các lỗi cơ bản thường gặp ở máy in]] · [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]

## Mở rộng theo option: RFID và linerless cutter

Đợt nghiên cứu ngày 2026-12-10 bổ sung 30 mục riêng: 15 RFID và 15 linerless cutter. Chỉ áp dụng khi máy có option tương ứng; không suy rộng sang cutter tiêu chuẩn hoặc máy khác. Độ xác minh cao theo User Guide hãng, chưa kiểm tra máy thực tế. Chi tiết: [[Zebra ZT411-ZT421 - 30 RFID và cutter linerless]]. [[Nguồn Zebra ZT411 ZT421 - User Guide chính hãng]]
