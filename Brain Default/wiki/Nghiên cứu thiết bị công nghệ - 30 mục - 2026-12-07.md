---
type: wiki
status: active
tags: [wiki, ho-tro-ky-thuat, may-in, may-tinh, camera, mang]
created: 2026-12-07
updated: 2026-12-07
source: [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]], [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]], [[Nguồn Reolink - thẻ SD và hình ảnh camera]], [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
---

# Nghiên cứu thiết bị công nghệ - 30 mục - 2026-12-07

Đợt hôm nay đã rà Wiki và nhật ký ngày 2026-12-06. Các 30 mục dưới đây là mã/triệu chứng khác các nội dung đã học trong ngày trước đó. Mỗi mục ghi đúng phạm vi hãng của nguồn; trạng thái “xác minh cao” nghĩa là tài liệu hãng nêu trực tiếp ý nghĩa hoặc quy trình, không phải chẩn đoán phần cứng thực tế tại chỗ.

## Máy in HP Smart Tank 6000/7000/7300 series

1. **E1/E2, cỡ giấy trong khay không khớp thiết lập in.** Hủy tác vụ, nạp đúng giấy hoặc sửa cỡ giấy trong phần mềm rồi gửi lại; đối chiếu khay và cài đặt, không cần tháo linh kiện. **Xác minh cao**, bảng mã HP cho Smart Tank 6000/7000/7300. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
2. **E3, carriage đầu in bị kẹt.** Tắt tác vụ, mở cửa tiếp cận mực và chỉ lấy giấy/vật cản nhìn thấy; bảo đảm nắp đầu in đóng đúng vị trí. HP cảnh báo không mở nắp đầu in. **Xác minh cao**, đúng series. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
3. **E4, kẹt giấy.** Gỡ giấy theo vùng có thể tiếp cận, nạp lại khay và nhấn Resume; không kéo mạnh hoặc dùng vật nhọn trong cơ cấu. **Xác minh cao**, đúng series. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
4. **E5, scanner không hoạt động.** Khởi động lại máy in rồi thử scan lại; nếu còn lỗi thì ghi lại trạng thái và liên hệ HP, không kết luận hỏng cụm scan từ một lần báo mã. **Xác minh cao**, đúng series. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
5. **E6, máy in ở trạng thái lỗi.** Khi máy đang bật, rút nguồn ở máy và ổ cắm, chờ 60 giây, cắm trực tiếp vào ổ tường rồi bật lại; nếu vẫn lỗi, liên hệ hỗ trợ. **Xác minh cao**, đúng series. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
6. **E7 cùng biểu tượng bình mực nhấp nháy, bình tương ứng hết mực.** Xác định màu theo biểu tượng rồi châm đúng bình và mực tương thích; không suy từ E7 đơn độc nếu biểu tượng màu không rõ. **Xác minh cao**, đúng series. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
7. **E8, lỗi nghiêm trọng.** Tắt rồi bật máy in và thử in; nếu lỗi lặp lại thì dừng và liên hệ HP, không tự tháo máy. **Xác minh cao** về hướng xử lý hãng, nguyên nhân linh kiện chưa xác định. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]
8. **E9, lỗi cập nhật firmware.** Tắt rồi bật lại và thử in; nếu lỗi tái diễn, liên hệ hỗ trợ HP. Không ngắt điện trong lúc máy đang tiến hành cập nhật firmware. **Xác minh cao**, đúng series. [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]]

## Máy tính Lenovo ThinkPad X13 Detachable Gen 1

9. **Mã đèn 0001, reset nền tảng không hoàn tất.** Lenovo hướng dẫn ngắt AC rồi giữ nút nguồn ít nhất 14 giây hoặc dùng lỗ emergency reset nếu model có, sau đó khởi động lại với AC. Nếu không khỏi, bước kế tiếp là thay bo mạch bởi dịch vụ. **Xác minh cao**, riêng X13 Detachable Gen 1. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
10. **Mã 0002, lỗi bus nội bộ.** Tài liệu chỉ định thay bo mạch bởi đơn vị dịch vụ; người dùng nên chụp chu kỳ đèn, ghi serial và chuyển kỹ thuật thay vì tự mở máy. **Xác minh cao**, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
11. **Mã 0003, lỗi lập trình bộ nhớ không mất dữ liệu trong mạch nguồn hệ thống.** Hãng chỉ định dịch vụ thay bo mạch; không có bước tự xử lý an toàn cho người dùng. **Xác minh cao**, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
12. **Mã 0282, lỗi module bộ nhớ.** Manual nêu lắp lại hoặc thay module rồi chuyển thay bo mạch nếu chưa hết; đây là quy trình bảo dưỡng, nên người dùng chỉ thực hiện nếu tài liệu/service policy cho phép, còn lại chuyển kỹ thuật. **Xác minh cao**, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
13. **Mã 0283, lỗi tài nguyên PCI.** Tài liệu nêu xử lý thiết bị PCIe bởi đơn vị dịch vụ, sau đó kiểm tra bo mạch nếu lỗi còn. Không tự tháo M.2 hoặc card PCIe khi chưa có kỹ năng. **Xác minh cao**, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
14. **Mã 0284, lỗi chức năng tuân thủ TCG, có thể là xác thực mã BIOS.** Đây là mô tả khả năng của Lenovo, không đủ kết luận BIOS hỏng chắc chắn; ghi mã và chuyển trung tâm dịch vụ. **Xác minh cao** về ý nghĩa do hãng nêu, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
15. **Mã 0285, lỗi chức năng TCG, có thể là khởi tạo TPM.** Ghi mã đèn và chuyển dịch vụ; tài liệu chỉ định bo mạch thuộc phạm vi sửa chữa service provider, không tự can thiệp TPM/BIOS. **Xác minh cao**, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]
16. **Mã 0286, lỗi đồ họa tích hợp.** Manual chỉ định thay bo mạch bởi đơn vị dịch vụ; mã là hướng chẩn đoán, không phải xác nhận linh kiện thực tế nếu chưa chạy quy trình hỗ trợ. **Xác minh cao**, riêng model. [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]]

## Camera Reolink

17. **Camera có khe SD báo “No SD card detected” hoặc 0 GB.** Tắt camera trước khi tháo lắp; xác nhận chiều, tiêu chuẩn/dung lượng tương thích, thử thẻ khác đạt chuẩn. Định dạng FAT32 có thể xóa dữ liệu, chỉ làm sau khi xác nhận đã sao lưu. **Xác minh cao**, phạm vi mọi thiết bị Reolink có khe SD. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]
18. **Không có video mới trên SD dù từng ghi bình thường.** Kiểm tra thẻ, lịch ghi, lịch sự kiện, trạng thái ghi đè, kết nối và thời gian hệ thống. Manual nêu video ghi thủ công không được lưu vào SD; xác nhận loại bản ghi trước khi kết luận mất dữ liệu. **Xác minh cao**, camera Reolink có SD. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]
19. **Playback camera không phát được.** Trước tiên xác nhận có video được ghi trên thẻ/NVR và thời điểm lọc phát lại chính xác; kiểm tra tình trạng SD và ghi hình theo troubleshooting của Reolink. Không format thẻ khi còn cần cứu video. **Xác minh cao** về hướng khoanh vùng, model cần đối chiếu. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]
20. **Ảnh ban đêm một nửa tối, nửa kia quá sáng.** Tài liệu Reolink liên hệ hiện tượng với góc lắp khiến IR phản xạ vào tường; chỉnh góc để tránh phản xạ trước khi reset hoặc thay camera. **Xác minh cao**, áp dụng theo bài hãng cho camera Reolink. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]
21. **IR không sáng khi xem ban đêm.** Kiểm tra Day/Night và IR ở Auto, ánh sáng mạnh/vật phản quang gần camera và ngưỡng chuyển màu nếu model có; chỉ cập nhật firmware theo hướng dẫn, hãng lưu ý ngoại lệ camera pin. **Xác minh cao**, phạm vi theo bài hỗ trợ Reolink. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]
22. **Không kết nối từ xa bằng Reolink Client.** Thử app trong LAN trước; nếu LAN hoạt động, phân biệt UID/IP/DDNS và kiểm tra kết nối Internet, firewall/VPN và cổng theo hướng dẫn chế độ dùng. Camera chạy pin chỉ hỗ trợ UID theo bài hãng. **Xác minh cao**, mọi camera/NVR Reolink. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]
23. **Nút reset không phản hồi.** Kiểm tra nguồn và dấu hiệu hoạt động, xem nút có hỏng không, rồi xác nhận thời gian/kiểu nhấn theo model cụ thể. Nếu vẫn không phản hồi, ghi model và liên hệ hỗ trợ; không kết luận camera hỏng chỉ từ thao tác reset. **Xác minh cao**, hướng dẫn áp dụng mọi camera nhưng thời gian nhấn theo model. [[Nguồn Reolink - thẻ SD và hình ảnh camera]]

## Thiết bị UniFi có đèn trắng/xanh tiêu chuẩn

24. **Trắng nhấp nháy, tắt luân phiên mỗi nửa giây.** Thiết bị đang khởi tạo/boot; chờ khởi động xong và không rút nguồn trong quá trình này. **Xác minh cao**, bảng trạng thái Ubiquiti cho UniFi AP/router/switch/UDM cơ bản có LED trắng/xanh. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
25. **Trắng sáng liên tục.** Thiết bị sẵn sàng được adopt; kiểm tra thiết bị quản lý UniFi và cùng mạng theo cách cài đặt phù hợp, không reset nếu chưa thử adopt bình thường. **Xác minh cao**, trong phạm vi LED được nêu. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
26. **Xanh sáng liên tục trên UniFi AP.** AP đã adopt và đang vận hành bình thường, phát Wi-Fi; kiểm tra SSID/client nếu người dùng vẫn không vào mạng, không nhầm với trạng thái của model có bảng LED riêng. **Xác minh cao**, trạng thái AP theo tài liệu Ubiquiti. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
27. **Xanh rồi tắt nhịp 5 giây trên AP.** AP mất kết nối mạng và đang tìm wireless uplink. Kiểm tra nguồn, đường Ethernet/uplink và tín hiệu uplink; không reset trước khi xác định topology. **Xác minh cao**, AP tiêu chuẩn theo bảng hãng. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
28. **Trắng/xanh nhấp nháy nhanh.** Firmware đang nâng cấp; không ngắt nguồn hoặc mạng cấp nguồn, chờ chu trình hoàn tất. **Xác minh cao**, Ubiquiti nêu rõ đây là trạng thái nâng cấp. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
29. **LED trắng-xanh-tắt luân phiên.** Thiết bị đang ở TFTP/recovery mode. Nếu không cố ý vào chế độ này, kiểm tra nút reset có bị kẹt; phục hồi firmware chỉ theo recovery guide cho model chính xác. **Xác minh cao**, trạng thái chung; hướng phục hồi tùy thiết bị. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
30. **LED tắt trên thiết bị UniFi.** Ubiquiti nêu thiết bị offline; kiểm tra nguồn, PoE tương thích và cáp Ethernet trước. Xác nhận theo Quick Start Guide model vì kiểu cấp nguồn/cổng khác nhau. **Xác minh cao**, bảng trạng thái hãng. [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]

## Phạm vi và chưa xác minh

- Đã đối chiếu tài liệu chính hãng trực tuyến ngày 2026-12-07. Không có thiết bị khách hàng nào được kiểm tra trực tiếp.
- Chưa xác minh phần cứng, firmware, cấu hình mạng hay nguyên nhân tại chỗ. Với Lenovo, nhiều hành động là dành cho đơn vị dịch vụ; với Reolink/UniFi cần nhận đúng model trước thao tác có thể xóa cấu hình hoặc dữ liệu.
- Các mục của lượt 2026-12-06 về Epson L3250/L3251, Dell/Windows, Hikvision/Reolink, Archer AX55, Synology DSM và APC UPS đã được loại trừ; các mục camera hôm nay là triệu chứng khác và không lấy lại mã/mục của lượt trước.

Liên quan: [[Nguồn HP Smart Tank 6000 7000 7300 - mã lỗi]] · [[Nguồn Lenovo ThinkPad X13 Detachable Gen 1 - mã đèn]] · [[Nguồn Reolink - thẻ SD và hình ảnh camera]] · [[Nguồn Ubiquiti UniFi - trạng thái đèn thiết bị]]
