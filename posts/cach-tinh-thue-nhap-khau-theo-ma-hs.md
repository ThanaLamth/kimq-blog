---
title: "Cách tính thuế nhập khẩu và thuế GTGT từ mã HS: ví dụ máy giặt, thuế 8% đến hết 12/2026"
slug: cach-tinh-thue-nhap-khau-theo-ma-hs
path: /kien-thuc/cach-tinh-thue-nhap-khau-theo-ma-hs
description: "Cách tính thuế nhập khẩu và thuế GTGT hàng nhập khẩu từ mã HS và giá CIF, có ví dụ số tròn cho máy giặt 8450.11.10 với ba mức thuế (thông thường, ưu đãi, ACFTA) và thuế GTGT 8% hoặc 10%."
category: Xuất nhập khẩu
tags: [thuế nhập khẩu, thuế GTGT hàng nhập khẩu, giá CIF, mã HS]
keywords: [cách tính thuế nhập khẩu, thuế nhập khẩu, thuế GTGT hàng nhập khẩu, tính thuế nhập khẩu theo mã HS]
author: Đội sản phẩm KimQ
published: 2026-12-17
updated: 2026-12-17
dataDate: 2026-12-17
lastReviewed: 2026-12-17
aiAssisted: true
sources:
  - https://xnk.kimq.tech/ma-hs/84501110
  - https://xnk.kimq.tech/hoi-dap
  - https://kv01.customs.gov.vn/index.jsp?pageId=3244&aid=212106&cid=5278
  - https://thuvienphapluat.vn/phap-luat/nghi-quyet-2042025qh15-co-hieu-luc-den-het-ngay-nao-chinh-sach-giam-thue-vat-tu-10-xuong-8-nam-2027-308885.html
status: ready
cluster: "Xuất nhập khẩu: tờ khai và thuế"
---

> Bài viết của [KimQ Tech](https://kimq.tech). Mã HS và mức thuế trong bài lấy từ trang tra cứu của [xnk.kimq.tech](https://xnk.kimq.tech/), trợ lý do KimQ Tech xây dựng. Phần ví dụ là phép tính minh hoạ.

# Cách tính thuế nhập khẩu và thuế GTGT từ mã HS: ví dụ máy giặt, thuế 8% đến hết 12/2026

**Thuế nhập khẩu = giá tính thuế x thuế suất theo mã HS. Thuế GTGT hàng nhập khẩu tính tiếp trên (giá tính thuế + thuế nhập khẩu), nhân thuế suất GTGT. Giá tính thuế thường là giá CIF, tức giá hàng cộng cước vận chuyển và bảo hiểm đến cửa khẩu nhập đầu tiên. Bài này tính từng bước cho một lô máy giặt dùng số tròn, với ba mức thuế nhập khẩu và hai mức GTGT (8% đến hết 31/12/2026, 10% từ 1/1/2027 nếu không gia hạn).** Chúng tôi mở trang mã HS của trợ lý xnk.kimq.tech ngày 17/12/2026. Phần tính là số học minh hoạ, không phải kết quả khai báo thật.

## Cần biết trước

- **Phải biết mã HS trước.** Thuế suất gắn với mã HS 8 số. Xem [HS code là gì](hs-code-la-gi.md) và [tra cứu mã HS](tra-cuu-ma-hs.md).
- **Có nhiều mức thuế nhập khẩu cho một mã.** Thông thường, ưu đãi (MFN) và các mức theo hiệp định thương mại tự do (FTA). Mức nào áp dụng tuỳ nước xuất xứ và chứng nhận xuất xứ (C/O).
- **Thuế GTGT tính sau thuế nhập khẩu**, nên thuế nhập khẩu cao kéo cả GTGT lên.
- **Thuế GTGT 8% có hạn.** [Hải quan khu vực 1](https://kv01.customs.gov.vn/index.jsp?pageId=3244&aid=212106&cid=5278) và [Thư Viện Pháp Luật](https://thuvienphapluat.vn/phap-luat/nghi-quyet-2042025qh15-co-hieu-luc-den-het-ngay-nao-chinh-sach-giam-thue-vat-tu-10-xuong-8-nam-2027-308885.html) cho biết mức giảm từ 10% xuống 8% theo Nghị quyết 204/2025/QH15 áp dụng từ 1/7/2025 đến hết 31/12/2026, với nhiều mặt hàng (không phải tất cả). Hạn 31/12/2026 rất gần, nên lô hàng khai từ 1/1/2027 phải kiểm tra lại mức mới.
- **Một số hàng còn chịu thuế khác**, như thuế tiêu thụ đặc biệt hoặc thuế bảo vệ môi trường. Ví dụ dưới đây không có các khoản này.

## Cách chúng tôi chọn nội dung

Chúng tôi mở trang mã HS 84501110 và trang danh sách mã HS trên xnk.kimq.tech, đọc từng dòng mức thuế và số hiệu văn bản mà trang ghi. Chúng tôi đọc trang hỏi đáp của site. Chúng tôi không khai tờ khai thật, không đối chiếu toàn văn nghị định, và không hỏi trợ lý qua nhóm Zalo. Công thức thuế lấy từ các bài tổng hợp công khai của đơn vị kế toán và logistics (ví dụ ketoanviethung.vn, luatdanviet.com.vn, acstax.vn), không phải từ toàn văn luật. Hãy đối chiếu hải quan cho từng lô.

## Công thức

| Khoản thuế | Công thức |
|---|---|
| Thuế nhập khẩu | Số lượng x giá tính thuế x thuế suất nhập khẩu |
| Thuế GTGT hàng nhập khẩu | (Giá tính thuế + thuế nhập khẩu + thuế tiêu thụ đặc biệt và thuế bảo vệ môi trường nếu có) x thuế suất GTGT |
| Giá CIF | Giá hàng (FOB) + cước vận chuyển quốc tế + bảo hiểm |

Với giá tính thuế, các bài tổng hợp ghi giá thực tế phải trả tính đến cửa khẩu nhập đầu tiên, thường tương đương giá CIF. Nếu hợp đồng mua theo FOB, hải quan cộng thêm cước và bảo hiểm.

## Bước 1: Lấy mã HS và mức thuế từ trang tra cứu

Trang mã HS 84501110 của xnk.kimq.tech ghi mặt hàng "Máy giặt gia dụng, loại tự động hoàn toàn, sức chứa không quá 6 kg vải khô một lần giặt" (mã 8450.11.10) với ba dòng thuế nhập khẩu:

![Trang mã HS 84501110 máy giặt gia dụng với thuế thông thường, ưu đãi và ACFTA](../images/cach-tinh-thue-nhap-khau-theo-ma-hs/xnk-ma-hs-84501110.webp)

*Ảnh chụp màn hình: Trang mã HS 84501110 máy giặt gia dụng với thuế thông thường, ưu đãi và ACFTA. Nguồn: [xnk.kimq.tech](https://xnk.kimq.tech/ma-hs/84501110), chụp ngày 17/12/2026.*

| Loại thuế | Mức | Điều kiện, văn bản trang ghi |
|---|---|---|
| Thuế thông thường | 37,5% | Hàng từ nước chưa có ưu đãi thương mại với Việt Nam. Quyết định 15/2023/QĐ-TTg |
| Thuế ưu đãi (MFN) | 25% | Nước có quan hệ thương mại bình thường. Nghị định 26/2023/NĐ-CP |
| Thuế FTA: ACFTA (ASEAN - Trung Quốc) | 5% | Cần C/O đúng mẫu, cột 2022-2027. Nghị định 118/2022/NĐ-CP |

Trang ghi rõ các hiệp định khác (ATIGA, EVFTA, CPTPP, AKFTA) chưa được đối chiếu trong bản này, và mục thuế GTGT cùng chính sách quản lý "chưa đối chiếu theo mã". Ngày đối chiếu trên trang là 10/12/2026. Đó là phần trang tự nhận chưa làm, nên chúng tôi cũng không khẳng định gì thêm.

## Bước 2: Tính với ba mức, giá CIF 100 triệu đồng

Giả sử một lô 10 máy giặt có tổng giá CIF 100.000.000 đồng, không có thuế khác. Đây là phép tính minh hoạ.

| | Thuế thông thường 37,5% | Ưu đãi 25% | ACFTA 5% |
|---|---|---|---|
| Thuế nhập khẩu | 37.500.000 | 25.000.000 | 5.000.000 |
| Giá tính GTGT (CIF + thuế NK) | 137.500.000 | 125.000.000 | 105.000.000 |
| GTGT 8% | 11.000.000 | 10.000.000 | 8.400.000 |
| GTGT 10% | 13.750.000 | 12.500.000 | 10.500.000 |
| **Tổng thuế, GTGT 8%** | **48.500.000** | **35.000.000** | **13.400.000** |
| **Tổng thuế, GTGT 10%** | **51.250.000** | **37.500.000** | **15.500.000** |

Đơn vị: đồng. Chênh lệch giữa ACFTA và ưu đãi là 21,6 triệu đồng (GTGT 8%) trên một lô 100 triệu, tức khoảng một phần năm giá trị hàng. Đó là lý do C/O quan trọng: hàng đủ điều kiện hưởng 5% nhưng thiếu C/O đúng mẫu sẽ bị tính 25% (hoặc mức khác tuỳ trường hợp).

## Bước 3: Kiểm tra GTGT và chính sách riêng của mặt hàng

Trang tra cứu chưa đối chiếu GTGT theo mã, nên bạn phải tự kiểm tra:

![Bài hướng dẫn kê khai hàng hoá áp dụng thuế GTGT giảm của Hải quan khu vực 1](../images/cach-tinh-thue-nhap-khau-theo-ma-hs/hq-kv1-vat.webp)

*Ảnh chụp màn hình: Bài hướng dẫn kê khai hàng hoá áp dụng thuế GTGT giảm của Hải quan khu vực 1. Nguồn: [kv01.customs.gov.vn](https://kv01.customs.gov.vn/index.jsp?pageId=3244&aid=212106&cid=5278), chụp ngày 17/12/2026.*

- Mặt hàng có thuộc nhóm được giảm xuống 8% không. Nghị quyết 204/2025/QH15 loại trừ một số nhóm (theo các bài tổng hợp: viễn thông, tài chính, ngân hàng, chứng khoán, bảo hiểm, bất động sản, kim loại và sản phẩm khai khoáng, than cốc, dầu mỏ tinh chế, sản phẩm hoá chất, hàng chịu thuế tiêu thụ đặc biệt và công nghệ thông tin). Máy giặt không rõ nằm ở đâu; chúng tôi không xác minh.
- Mặt hàng có cần giấy phép, kiểm tra chuyên ngành hoặc bị hạn chế không. Với máy giặt, chúng tôi không biết.
- Ngày đăng ký tờ khai. Thuế tính theo thuế suất tại thời điểm đăng ký tờ khai. Lô đăng ký sau 31/12/2026 sẽ theo mức GTGT mới.

## Bước 4: Dùng trợ lý hoặc cổng hải quan

Trợ lý xnk.kimq.tech cho hỏi bằng tên hàng và nước xuất xứ trong nhóm Zalo, trả lời mã HS gần nhất, thuế nhập khẩu, GTGT và chính sách quản lý kèm số hiệu văn bản. Trang của trợ lý hiện có 50 mã đã có trang riêng, xếp theo chương (ví dụ chương 09 cà phê, chương 10 gạo, chương 33 mỹ phẩm, chương 84 máy). Chúng tôi chưa hỏi trợ lý qua Zalo, nên không đánh giá chất lượng câu trả lời của nó. Sau khi khai, bạn có thể [tra cứu thông tin tờ khai](tra-cuu-thong-tin-to-khai-hai-quan.md) và xem [nợ thuế, nộp thuế](tra-cuu-no-thue-hai-quan.md) trên cổng hải quan. Cổng hải quan có trang "Tra cứu biểu thuế và CSDL danh mục hàng hoá XK, NK Việt Nam" để đối chiếu.

![Danh sách 50 mã HS có trang riêng trên xnk.kimq.tech, xếp theo chương](../images/cach-tinh-thue-nhap-khau-theo-ma-hs/xnk-ma-hs-list.webp)

*Ảnh chụp màn hình: Danh sách 50 mã HS có trang riêng trên xnk.kimq.tech, xếp theo chương. Nguồn: [xnk.kimq.tech](https://xnk.kimq.tech/ma-hs), chụp ngày 17/12/2026.*

## Sai sót thường gặp

| Lỗi | Hậu quả |
|---|---|
| Dùng giá FOB thay giá CIF | Thuế thấp hơn thực tế, bị truy thu khi hải quan xác định lại trị giá |
| Quên C/O đúng mẫu | Mất mức thuế FTA, tính ưu đãi hoặc thông thường |
| Tính GTGT trên giá CIF mà không cộng thuế nhập khẩu | GTGT thấp hơn thực tế |
| Dùng mức GTGT 8% cho lô khai từ 1/1/2027 | Thiếu thuế |
| Chọn mã HS sai | Sai toàn bộ phép tính |

## Chúng tôi chưa kiểm tra

- Không tính trên tờ khai thật và không so với kết quả hải quan.
- Không đọc toàn văn Nghị định 26/2023, 118/2022, Quyết định 15/2023 hay Nghị quyết 204/2025. Mức thuế lấy từ trang tra cứu của xnk.kimq.tech.
- Không kiểm tra GTGT 8% có áp dụng cho máy giặt hay không.
- Không kiểm tra chính sách quản lý (giấy phép, kiểm tra chuyên ngành) của mã 8450.11.10.
- Không hỏi trợ lý qua nhóm Zalo.
- Không xác minh khả năng gia hạn giảm GTGT sau 31/12/2026.

## Câu hỏi thường gặp

### Thuế nhập khẩu tính thế nào?
Số lượng x giá tính thuế (thường là giá CIF) x thuế suất theo mã HS và nước xuất xứ.

### Thuế GTGT hàng nhập khẩu tính trên giá nào?
Trên giá tính thuế cộng thuế nhập khẩu (và các thuế khác nếu có), rồi nhân thuế suất GTGT.

### Hiện thuế GTGT là 8% hay 10%?
Theo nguồn của Hải quan và các bài tổng hợp, mức giảm 8% áp dụng đến hết 31/12/2026 với nhiều mặt hàng, và từ 1/1/2027 quay về 10% nếu không có quy định mới. Kiểm tra thông báo mới trước khi khai.

### Một mã HS có mấy mức thuế?
Thường ba nhóm: thông thường, ưu đãi MFN và các mức FTA. Máy giặt 8450.11.10 trên trang tra cứu có 37,5%, 25% và ACFTA 5%.

### C/O mẫu E là gì?
Chứng nhận xuất xứ theo ACFTA (ASEAN - Trung Quốc). Trang ghi mức 5% cần C/O đúng mẫu.

### Trang xnk.kimq.tech có tính thuế cho cả lô hàng không?
Chúng tôi không thấy công cụ tính tổng thuế cho lô hàng; trang cho biết mức thuế theo mã. Phép tính trong bài là ví dụ của chúng tôi.

## Liên kết nhanh

- Trang mã HS 84501110: https://xnk.kimq.tech/ma-hs/84501110
- Danh sách mã HS: https://xnk.kimq.tech/ma-hs
- Hỏi đáp xnk: https://xnk.kimq.tech/hoi-dap
- Cổng hải quan: https://www.customs.gov.vn/

---

> Bài viết có sử dụng AI hỗ trợ soạn thảo. Nội dung và số liệu được đối chiếu với nguồn chính thức ngày 17/12/2026 ở phần có ghi nguồn chính thức; phần dùng nguồn phụ đã được ghi rõ. Ảnh là ảnh chụp màn hình trang gốc, có ghi nguồn và ngày chụp.

## Về KimQ Tech

[KimQ Tech](https://kimq.tech) xây giải pháp AI và tự động hoá vận hành cho doanh nghiệp Việt. Trợ lý tra cứu xuất nhập khẩu [xnk.kimq.tech](https://xnk.kimq.tech/) là sản phẩm của KimQ Tech. Cần tư vấn? [Liên hệ KimQ Tech](https://kimq.tech/lien-he) hoặc email contact@kimq.tech.

---

*Thông tin kiểm tra trên các trang nguồn ngày 17/12/2026 và có thể thay đổi. Bài chỉ mang tính thông tin, không phải tư vấn pháp lý hay khai báo hải quan.*
