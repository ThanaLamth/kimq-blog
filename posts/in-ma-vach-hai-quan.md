---
title: "In mã vạch hải quan: cách in bảng kê mã vạch phương tiện chứa hàng và tra cứu tờ khai (12/2026)"
slug: in-ma-vach-hai-quan
path: /kien-thuc/in-ma-vach-hai-quan
description: "In mã vạch hải quan là in bảng kê mã vạch phương tiện chứa hàng của tờ khai. Bốn trường cần nhập, cách tra cứu tờ khai, lỗi thường gặp và điều bài này không làm được."
category: Xuất nhập khẩu
tags: [in mã vạch hải quan, bảng kê mã vạch, tra cứu tờ khai hải quan, tờ khai hải quan, xuất nhập khẩu]
keywords: [in mã vạch hải quan, in bảng kê mã vạch hải quan, mã vạch hải quan, tra cứu thông tin tờ khai, tra cứu tờ khai hải quan]
author: Đội sản phẩm KimQ
published: 2026-12-07
updated: 2026-12-07
dataDate: 2026-12-07
lastReviewed: 2026-12-07
aiAssisted: true
sources:
  - https://www.customs.gov.vn/
  - https://pus.customs.gov.vn/faces/ContainerBarcode
  - https://www.customs.gov.vn/index.jsp?pageId=136&cid=93
status: ready
cluster: "Xuất nhập khẩu: mã HS"
---

> Bài viết của [KimQ Tech](https://kimq.tech). KimQ Tech có trợ lý hỏi mã HS và thuế tại [xnk.kimq.tech](https://xnk.kimq.tech/), nhưng trợ lý này không in mã vạch hải quan (xem phần cuối bài).

# In mã vạch hải quan: cách in bảng kê mã vạch phương tiện chứa hàng và tra cứu tờ khai

**"In mã vạch hải quan" là in bảng kê mã vạch phương tiện chứa hàng của một tờ khai, trên trang dịch vụ công của Cục Hải quan.** Trang này hỏi bốn thông tin: mã doanh nghiệp, số tờ khai, mã hải quan và ngày tờ khai. Nó không phải mã vạch sản phẩm in trên bao bì. Bài này chỉ rõ trang chính thức, bốn ô cần điền lấy từ đâu trên tờ khai, cách tra cứu thông tin tờ khai và các lỗi hay gặp. Chúng tôi mở trực tiếp các trang này vào ngày 7/12/2026 nhưng không nhập dữ liệu thật vì không có tờ khai để thử.

## Cần biết trước

- **Tên đúng của mục này là "In bảng kê mã vạch, phương tiện chứa hàng".** Trang chủ [customs.gov.vn](https://www.customs.gov.vn/) liệt kê mục này ở khung tiện ích bên phải.
- **Trang in nằm trên pus.customs.gov.vn.** Tiêu đề trang là "Kiểm tra số kiện, container, phương tiện chứa hàng đủ điều kiện qua khu vực giám sát hải quan".
- **Bốn trường đều có dấu sao bắt buộc.** Mã doanh nghiệp, số tờ khai, mã hải quan và ngày tờ khai (định dạng dd/mm/yyyy).
- **Trang tra cứu tờ khai là một trang khác.** Nó hỏi số tờ khai, mã doanh nghiệp, số chứng minh thư và có mã captcha.
- **Chúng tôi chưa thử bấm "Lấy thông tin" với dữ liệu thật.** Mọi mô tả về kết quả trả về lấy từ nguồn phụ và được ghi rõ.

## Cách chúng tôi chọn nội dung

Chúng tôi mở [trang in bản kê mã vạch](https://pus.customs.gov.vn/faces/ContainerBarcode), [trang tra cứu thông tin tờ khai](https://www.customs.gov.vn/index.jsp?pageId=136&cid=93) và trang chủ cổng Hải quan bằng trình duyệt, chụp màn hình và đọc các ô, nhãn, tên mục. Phần căn cứ pháp lý, cách xác định khi nào in được và danh sách lỗi lấy từ một bản hướng dẫn trên alodev.vn (kiểm tra ngày 25/09/2026), đây là nguồn phụ và chúng tôi chưa đối chiếu với văn bản gốc. Bài không thay thế hướng dẫn của cơ quan hải quan hay của cảng. xnk.kimq.tech là sản phẩm của KimQ Tech, đơn vị đăng bài này.

## Các thuật ngữ trong bài

| Thuật ngữ | Giải thích ngắn |
|---|---|
| Tờ khai hải quan | Hồ sơ khai báo hàng xuất nhập khẩu với cơ quan hải quan |
| Bảng kê mã vạch | Danh sách container, kiện hoặc phương tiện chứa hàng của tờ khai, kèm mã vạch |
| Mã doanh nghiệp | Trường nhập định danh doanh nghiệp trên trang in. Cần lấy đúng theo tờ khai |
| Mã hải quan | Mã đơn vị hải quan nơi đăng ký tờ khai |
| Khu vực giám sát hải quan | Nơi hàng chịu giám sát, ví dụ cảng, kho, bãi, cửa khẩu |

## Mã vạch hải quan dùng để làm gì

Theo bản hướng dẫn của alodev.vn, sau khi tờ khai đủ điều kiện đưa hàng qua khu vực giám sát, hệ thống có danh sách container hoặc kiện hàng của tờ khai. Bảng kê này có mã vạch để công chức hải quan quét và đối chiếu tại cổng cảng, kho, bãi. Người đi lấy hoặc hạ hàng xuất trình bảng kê cùng giấy tờ khác theo yêu cầu của cảng.

Cũng theo nguồn này, căn cứ là các điều 52, 52a, 52b của Thông tư 38/2015/TT-BTC (đã sửa bởi Thông tư 39/2018/TT-BTC và Thông tư 121/2025/TT-BTC). Tại nơi đã kết nối, hải quan gửi danh sách cho doanh nghiệp cảng bằng điện tử, tại nơi chưa kết nối thì danh sách được in. Chúng tôi chưa đọc các điều khoản này, nên không khẳng định cảng nào cần bản in. Hãy hỏi cảng hoặc hãng tàu trước khi đi.

## Bước 1: vào đúng trang in

Từ trang chủ [customs.gov.vn](https://www.customs.gov.vn/), nhìn khung tiện ích bên phải và chọn "In bảng kê mã vạch, phương tiện chứa hàng". Trang chủ cũng có các mục "Tra cứu Biểu thuế - Mã HS", "Tra cứu nợ thuế", "Tra cứu thông tin tờ khai hải quan". Mục in bảng kê cũng nằm trong nhóm "Các dịch vụ công khác" ở menu bên trái của trang dịch vụ công.

![Trang chủ cổng Hải quan với mục In bảng kê mã vạch, phương tiện chứa hàng](../images/in-ma-vach-hai-quan/customs-home.webp)

*Ảnh chụp màn hình: Trang chủ cổng Hải quan với mục In bảng kê mã vạch, phương tiện chứa hàng. Nguồn: [customs.gov.vn](https://www.customs.gov.vn/), chụp ngày 07/12/2026.*

Trang in hiển thị thanh menu của hệ thống "Dịch vụ công trực tuyến HQ36a" gồm Trang chủ, Danh sách thủ tục, In bản kê mã vạch, Hướng dẫn, Tra cứu TT phương tiện và Đăng nhập. Phần chân trang ghi bản quyền 2005-2013 và đề nghị dùng trình duyệt IE9 hoặc Firefox 30 trở lên. Đó là dòng thông báo cũ trên trang, chúng tôi mở bằng Chrome và trang vẫn hiển thị bình thường.

## Bước 2: điền bốn trường

Bảng dưới đây gồm tên trường đọc trực tiếp trên trang và nơi lấy dữ liệu theo bản hướng dẫn của alodev.vn.

![Trang In bản kê mã vạch trên pus.customs.gov.vn với bốn trường bắt buộc, để trống](../images/in-ma-vach-hai-quan/pus-barcode.webp)

*Ảnh chụp màn hình: Trang In bản kê mã vạch trên pus.customs.gov.vn với bốn trường bắt buộc, để trống. Nguồn: [pus.customs.gov.vn](https://pus.customs.gov.vn/faces/ContainerBarcode), chụp ngày 07/12/2026.*

| Trường trên trang | Nhập gì | Lấy ở đâu (theo nguồn phụ) |
|---|---|---|
| Mã doanh nghiệp | Mã số thuế của người khai hải quan, tức người xuất hoặc nhập khẩu đứng tên tờ khai | Ô người xuất khẩu, nhập khẩu trên tờ khai |
| Số tờ khai | Số do hệ thống cấp khi đăng ký tờ khai | Phần đầu tờ khai hoặc thông báo của đại lý hải quan |
| Mã hải quan | Mã đơn vị hải quan nơi đăng ký tờ khai | Ô cơ quan hải quan trên tờ khai, không tự đoán theo tên cảng |
| Ngày tờ khai | Ngày đăng ký tờ khai, dạng dd/mm/yyyy | Ô ngày đăng ký trên tờ khai |

Sau khi điền, bấm "Lấy thông tin". Theo nguồn phụ, nếu tờ khai đủ điều kiện, trang hiện danh sách container hoặc kiện hàng kèm mã vạch để in. Nên lưu thêm một bản PDF theo số tờ khai.

## Khi trang không trả kết quả

Danh sách dưới đây từ bản hướng dẫn của alodev.vn, chúng tôi chưa tái hiện được vì không có tờ khai thật:

1. Tờ khai chưa thông quan hoặc chưa được giải phóng hàng. Hãy kiểm tra trạng thái tờ khai trên phần mềm khai báo hoặc hỏi đại lý.
2. Nhập mã hải quan theo đơn vị cũ hoặc theo tên cảng. Dùng đúng mã in trên tờ khai.
3. Ngày tờ khai sai định dạng hoặc lấy theo ngày thông quan thay vì ngày đăng ký.
4. Dùng mã của đại lý hải quan thay vì mã của chủ hàng đứng tên tờ khai.
5. Hàng đi qua cảng đã kết nối điện tử, có thể không cần bản in.

Nguồn này cũng nói nhiều hướng dẫn trên mạng còn dẫn tới địa chỉ cũ trên customs.gov.vn đã báo lỗi 404 khi họ kiểm ngày 25/09/2026. Vì vậy hãy đi từ trang chủ chính thức thay vì lưu đường dẫn từ một bài viết khác.

## Tra cứu thông tin tờ khai hải quan

Trang [Tra cứu thông tin tờ khai hải quan](https://www.customs.gov.vn/index.jsp?pageId=136&cid=93) nằm trong mục "Dịch vụ công trực tuyến", nhóm "Các dịch vụ công khác". Trang có ba ô là số tờ khai, mã doanh nghiệp và số chứng minh thư, cộng một mã captcha, rồi nút "Lấy thông tin".

![Trang Tra cứu thông tin tờ khai hải quan của Cục Hải quan, để trống](../images/in-ma-vach-hai-quan/customs-tokhai.webp)

*Ảnh chụp màn hình: Trang Tra cứu thông tin tờ khai hải quan của Cục Hải quan, để trống. Nguồn: [customs.gov.vn](https://www.customs.gov.vn/index.jsp?pageId=136&cid=93), chụp ngày 07/12/2026.*

Menu cùng nhóm còn có "In mã định danh hàng hóa", "Tra cứu Biểu thuế và CSDL về Danh mục hàng hóa XK, NK Việt Nam", "Tra cứu phương tiện nhập khẩu" và "Danh sách Container soi chiếu". Chúng tôi chỉ đọc tên các mục, chưa mở và thử từng mục.

Một lưu ý thực tế: số tờ khai và mã doanh nghiệp là thông tin nhạy cảm của doanh nghiệp. Chỉ nhập vào trang của cơ quan hải quan, không nhập vào trang lạ yêu cầu "tra cứu mã vạch hộ".

## Nhận định của chúng tôi

- Cụm "in mã vạch hải quan" dễ gây nhầm. Nó là một chức năng cụ thể trên cổng dịch vụ công, cần tờ khai đã đủ điều kiện. Nó không liên quan đến mã vạch sản phẩm.
- Phần lớn lỗi nằm ở việc nhập sai một trong bốn trường, nhất là mã hải quan và ngày tờ khai. Hãy sao chép từ tờ khai thay vì gõ theo trí nhớ.
- Đây là chức năng của cơ quan hải quan, KimQ Tech không cung cấp. Trợ lý xnk.kimq.tech trả lời về mã HS, thuế và chính sách mặt hàng, không in mã vạch và không tra tờ khai. Nếu cần các việc đó, dùng cổng Hải quan hoặc hỏi đại lý khai báo.

## Chúng tôi chưa kiểm tra

- Kết quả khi bấm "Lấy thông tin" với tờ khai thật, vì chúng tôi không có tờ khai và không nhập dữ liệu giả.
- Các điều 52, 52a, 52b Thông tư 38/2015/TT-BTC và các thông tư sửa đổi.
- Cảng, kho, bãi nào đã kết nối điện tử và không cần bản in.
- Các mục "In mã định danh hàng hóa", "Danh sách Container soi chiếu" và "Tra cứu phương tiện nhập khẩu".
- Nơi nhập khẩu thực tế của mã doanh nghiệp (mã số thuế hay mã khác) khi khác với bản hướng dẫn nguồn phụ.

## Câu hỏi thường gặp

### In mã vạch hải quan là gì?
Là in bảng kê mã vạch phương tiện chứa hàng của tờ khai trên trang dịch vụ công của Cục Hải quan, để chứng minh hàng đủ điều kiện qua khu vực giám sát. Mô tả chức năng theo trang chính thức và bản hướng dẫn nguồn phụ.

### In mã vạch hải quan ở đâu?
Vào [customs.gov.vn](https://www.customs.gov.vn/), chọn "In bảng kê mã vạch, phương tiện chứa hàng". Trang in nằm trên pus.customs.gov.vn.

### Cần nhập những gì để in?
Bốn trường bắt buộc: mã doanh nghiệp, số tờ khai, mã hải quan và ngày tờ khai (dd/mm/yyyy).

### Vì sao không in được?
Các nguyên nhân thường gặp: tờ khai chưa thông quan hoặc chưa giải phóng hàng, nhập sai mã hải quan, sai ngày, hoặc dùng sai mã doanh nghiệp. Danh sách này từ nguồn phụ.

### Tra cứu thông tin tờ khai cần gì?
Trang tra cứu hỏi số tờ khai, mã doanh nghiệp, số chứng minh thư và mã captcha.

### Mã vạch hải quan có phải mã HS không?
Không. Mã HS phân loại mặt hàng, xem bài [HS code là gì](hs-code-la-gi.md) và [tra cứu mã HS](tra-cuu-ma-hs.md). Bảng kê mã vạch là danh sách container hoặc kiện hàng của một tờ khai.

---

> Bài viết có sử dụng AI hỗ trợ soạn thảo. Nội dung và số liệu được đối chiếu với nguồn chính thức ngày 07/12/2026 ở phần có ghi nguồn chính thức; phần dùng nguồn phụ đã được ghi rõ. Ảnh là ảnh chụp màn hình trang gốc, có ghi nguồn và ngày chụp.

## Về KimQ Tech

[KimQ Tech](https://kimq.tech) xây giải pháp AI và tự động hoá vận hành cho doanh nghiệp Việt. Trợ lý tra cứu xuất nhập khẩu [xnk.kimq.tech](https://xnk.kimq.tech/) là sản phẩm của KimQ Tech. Cần tư vấn? [Liên hệ KimQ Tech](https://kimq.tech/lien-he) hoặc email contact@kimq.tech.

---

*Thông tin kiểm tra trên các trang nguồn ngày 07/12/2026 và có thể thay đổi. Bài chỉ mang tính thông tin, không phải tư vấn pháp lý hay khai báo hải quan.*
