# Họa phổ tu tiên

Tra mẫu cho một cảnh, đặt hai hình cạnh nhau hoặc xem từng khung của ảnh động. Thư viện chạy ngay trong trình duyệt, kể cả khi mất mạng.

**Phạm vi [MIT](LICENSE) chỉ gồm mã nguồn gốc trong `index.html` và `Khung-hinh.js`.** Ảnh, biểu tượng, dữ liệu và nội dung bên thứ ba đều nằm ngoài phạm vi này, kể cả khi được nhúng trong hai tệp trên.

[Đóng góp và kiểm thử](CONTRIBUTING.md) · [Tích hợp trình xem](docs/frame-player.md)

**English** · [Inspect your own GIF, WebP or APNG offline](docs/frame-player.md). Export a full-size PNG and frame timings, or use `<hoa-pho-player>` in your app. The standalone viewer needs no gallery assets or third-party libraries.

## Bắt đầu

| Bạn muốn làm gì? | Cách mở |
| --- | --- |
| Tra 1.702 mẫu, 2.011 ảnh và 24 gợi ý phối cảnh | [Tải ZIP](https://github.com/ntnguyenfpt-bit/Tu-Tien-Phuc-Trang/archive/refs/heads/main.zip), giải nén toàn bộ và mở `index.html` bằng Chrome hoặc Edge. Ở **Theo cảnh**, gõ `ben do duoi lieu` rồi mở **C001** để đổi góc nhìn. |
| Xem GIF, WebP hoặc APNG của bạn | Mở **Ảnh động riêng** và thả tệp vào khung. Chọn **Tải HTML độc lập** để có một tệp chạy riêng, không kèm tư liệu. |
| Nhúng trình xem vào trang khác | Chọn **Lấy mã JavaScript**. [Ví dụ tích hợp](docs/frame-player.md) dùng thẻ `<hoa-pho-player>` và một tệp JS, không cần thư viện ngoài. |

### Xem từng khung trên máy

Mở **Ảnh động riêng** trên máy tính hoặc thêm `#khung` vào cuối địa chỉ tệp `index.html`. Chế độ này chỉ cần [index.html](index.html). Trình xem dùng `ImageDecoder` của trình duyệt. Ảnh đứng yên lúc mở. Bấm vào vùng xem rồi dùng **←** và **→** để đổi khung, hoặc kéo thanh trượt. **Lưu khung PNG** giữ nguyên kích thước khung. **Thời lượng CSV** ghi thời điểm bắt đầu và thời lượng từng khung theo mili giây, độc lập với tốc độ phát đang chọn.

Nếu dùng dòng lệnh, từ thư mục repo chạy lệnh sau với Python 3.12 để lấy cùng hai tệp mà không cần mở trình duyệt.

```sh
python tools/export_player.py ../hoa-pho-player
```

Mở `hoa-pho-player.html` bằng Chrome hoặc Edge, hoặc dùng `hoa-pho-player.js` trong dự án của bạn. Cả hai giữ thông báo MIT của mã gốc. Tệp người dùng mở và dữ liệu thư viện không đi theo bản xuất.

## Cổ trùng

[847 biểu tượng trong 6 cấp chuyển](12-Co-trung-Co-Tien-Lo/) từ [Wiki Cổ Tiên Lộ](https://cotienlo.com/wiki/co.html). Mở **index.html → Cổ trùng** để lọc theo dáng, màu, lưu phái hoặc vai trò. Thử **U274** cho tằm vàng, **U061** cho lá cuộn và **U703** cùng **U704** cho hai biến thể rết. Ảnh PNG nền trong suốt, 34 × 34 px, có thể phóng 8× để xem từng điểm ảnh.

[![Ba mươi cổ trùng theo năm nhóm tạo hình](Xem-nhanh/Co-trung.png)](12-Co-trung-Co-Tien-Lo/)

## Dị thú và kỳ vật

[48 mẫu trong sáu nhóm](11-Di-thu-va-ky-vat/) gồm cổ trùng bọc giáp, mặt thú và khiên, thân rồng và vây, ấu trùng có cánh, linh diệp và vòng ngọc. Trong **index.html → Kỳ vật**, lọc theo nền hoặc chọn một mẫu để so với hình đã có. Thử **Y003** cho giáp tím, **Y009** cho khiên, **Y017** cho vảy và sừng, **Y027** cho sâu mặt tròn, **Y033** cho dáng lá và **Y041** cho nhẫn đầu rồng.

[![Mười hai hình trong kho dị thú và kỳ vật](Xem-nhanh/Di-thu-va-ky-vat.png)](11-Di-thu-va-ky-vat/)

## Cử chỉ tay

[16 mẫu cử chỉ tay](10-Cu-chi-tay/) gồm thủ ấn, hành lễ, đối thoại, sinh hoạt và các bảng nhiều tư thế. Trong **index.html**, chọn **Cử chỉ tay**. Tra **G001** để xem mười hai thủ ấn, **G005** để xem bàn tay mời và **G014** để so dáng ngón tay.

## Biểu cảm, mắt và khẩu hình

[Kho 140 bảng](09-Bieu-cam/) · [Sổ tra 256 nét theo cảm xúc](Xem-nhanh/So-tra-256-net-mat.pdf) · [Phân loại 287 ảnh](09-Bieu-cam/Phan-loai.csv) · [Tọa độ mặt, mắt và miệng](09-Bieu-cam/Chi-tiet-net.csv)

Mở **index.html → Biểu cảm** để lọc mắt, miệng, ngũ quan rời, đầu liền tóc, meme và hiệu ứng. Thử **E002** cho nam tu, **E003** cho nữ tu, **E039** cho cảnh hài và **E089** cho nét tà. Vào **Thử biểu cảm** để tra từng nét trong 17 bảng đã đánh dấu, xem riêng mắt và miệng hoặc đối chiếu trên nhân vật.

[![Tám ví dụ biểu cảm trên các nhân vật trong kho](Xem-nhanh/Can-mat.png)](09-Bieu-cam/)

Ảnh trong kho là bản xem trước. Quyền sử dụng trực tiếp trong phim và tệp dựng tại nguồn cần được kiểm tra riêng.

## Nhân vật, bối cảnh và vật phẩm

[Xem nhanh 25 mẫu](Xem-nhanh/Xem-truoc.png) · [Sổ tra 369 mẫu cho điện thoại, PDF 64 trang](Xem-nhanh/So-tra-369-mau.pdf)

Trong sổ tra, chạm vào tên nhóm ở mục lục để nhảy tới phần cần xem. Người phàm bắt đầu ở trang 2, bối cảnh ở trang 13, pháp thuật ở trang 27, vật phẩm ở trang 44 và tóc ở trang 61. Mỗi ảnh động có một khung đại diện. Gõ mã mẫu vào thư viện HTML để xem chuyển động.

Mở **index.html** trên máy để tra theo nhân vật, bối cảnh, pháp thuật hoặc vật phẩm. Trang **Theo cảnh** đặt mỗi địa điểm cạnh bốn mẫu có thể dùng chung. Gõ không dấu, mã mẫu hoặc tên gốc tiếng Trung để tìm trong toàn bộ thư viện.

| Bến sông | Người chèo đò | Thuyền mui nan |
| --- | --- | --- |
| ![Bến đò dưới liễu](05-Boi-canh/01-song-nuoc/C001-ben-do-duoi-lieu-01-tu-bo.png) | ![Người chèo đò áo nâu](04-Nguoi-pham/02-nong-ngu/D020-nguoi-cheo-do-ao-nau.png) | ![Thuyền có mui nan](07-Phap-khi-va-vat-pham/13-duong-xa/V099-thuyen-co-mui-nan.png) |
| C001 · Hai hướng nhìn | D020 · Áo ngắn và nón đan | V099 · Ba góc của thuyền |

## Mở ngoại tuyến

1. [Tải bản ZIP của nhánh main](https://github.com/ntnguyenfpt-bit/Tu-Tien-Phuc-Trang/archive/refs/heads/main.zip).
2. Giải nén toàn bộ vào cùng một thư mục. Giữ **Khung-hinh.js** cạnh **index.html** để có bộ điều khiển ảnh động.
3. Mở **index.html** bằng Chrome hoặc Edge. Việc duyệt hình, tìm kiếm, xem chậm, so sánh và ghi chú đều dùng được khi máy không có mạng. Các liên kết nguồn cần mạng.

Nếu cần cả lịch sử thay đổi, dùng Git.

~~~sh
git clone https://github.com/ntnguyenfpt-bit/Tu-Tien-Phuc-Trang.git
~~~

## Các kho ảnh

| Kho | Mã | Mẫu | Ảnh |
| --- | --- | ---: | ---: |
| [Trang phục](01-Trang-phuc/) | P001 – P137 | 137 | 159 |
| [Mặt nạ](02-Mat-na/) | M001 – M006 | 6 | 6 |
| [Linh thú và yêu quái](03-Linh-thu-va-yeu-quai/) | T001 – T139 | 139 | 139 |
| [Người phàm](04-Nguoi-pham/) | D001 – D063 | 63 | 65 |
| [Bối cảnh](05-Boi-canh/) | C001 – C084 | 84 | 189 |
| [Pháp tướng, chiêu thức và hiệu ứng](06-Phap-tuong-va-chieu-thuc/) | H001 – H100 | 100 | 120 |
| [Pháp khí và vật phẩm](07-Phap-khi-va-vat-pham/) | V001 – V100 | 100 | 113 |
| [Tóc và phụ kiện](08-Toc-va-phu-kien/) | K001 – K022 | 22 | 22 |
| [Biểu cảm và mắt](09-Bieu-cam/) | E001 – E140 | 140 | 287 |
| [Cử chỉ tay](10-Cu-chi-tay/) | G001 – G016 | 16 | 16 |
| [Dị thú và kỳ vật](11-Di-thu-va-ky-vat/) | Y001 – Y048 | 48 | 48 |
| [Cổ trùng](12-Co-trung-Co-Tien-Lo/) | U001 – U849 | 847 | 847 |

[Danh mục cổ trùng](12-Co-trung-Co-Tien-Lo/Danh-muc.csv) giữ cả hai mã U518 và U583 chỉ có chữ đại diện trên wiki. Tổng số mẫu chỉ tính các mã có hình.

[Hai hình mẫu ban đầu](00-Anh-doi-chieu/) được giữ riêng. Mỗi mã là một thẻ, có thể gồm nhiều góc nhìn hoặc nhiều mẫu vật trên cùng một bảng. Có 68 địa điểm với nhiều ảnh và 20 hiệu ứng kèm bản tĩnh từ nguồn thứ hai.

## Tra nhanh theo cảnh

| Địa điểm | Vai và đồ vật nên xem cùng |
| --- | --- |
| [C001 · Bến đò dưới liễu](05-Boi-canh/01-song-nuoc/C001-ben-do-duoi-lieu-01-tu-bo.png) | [D020 · Người chèo đò áo nâu](04-Nguoi-pham/02-nong-ngu/D020-nguoi-cheo-do-ao-nau.png) · [P133 · Nón tre và áo tơi](01-Trang-phuc/08-Mau-dat/P133-non-tre-va-ao-toi-01.png) · [V099 · Thuyền có mui nan](07-Phap-khi-va-vat-pham/13-duong-xa/V099-thuyen-co-mui-nan.png) |
| [C002 · Lò rèn đầu trấn](05-Boi-canh/02-pho-nghe/C002-lo-ren-dau-tran-01-mat-tien.png) | [D001 · Thợ rèn chít khăn đỏ](04-Nguoi-pham/01-tho-thu-cong/D001-tho-ren-chit-khan-do.png) · [D009 · Thợ đá đeo sọt](04-Nguoi-pham/01-tho-thu-cong/D009-tho-da-deo-sot.png) · [V050 · Quặng tinh thể tím và lam](07-Phap-khi-va-vat-pham/05-duoc-lieu/V050-quang-tinh-the-tim-va-lam-01-quang-tim.png) |
| [C003 · Gian thuốc và tủ dược liệu](05-Boi-canh/02-pho-nghe/C003-gian-thuoc-va-tu-duoc-lieu-02-sau-quay.webp) | [D003 · Lang trung mang hòm](04-Nguoi-pham/03-y-duoc/D003-lang-trung-mang-hom.png) · [V047 · Bảng dược liệu phàm gian](07-Phap-khi-va-vat-pham/05-duoc-lieu/V047-bang-duoc-lieu-pham-gian.png) · [V051 · Gói thuốc buộc dây](07-Phap-khi-va-vat-pham/05-duoc-lieu/V051-goi-thuoc-buoc-day.png) |
| [C004 · Từ đường gia tộc](05-Boi-canh/03-gia-toc/C004-tu-duong-gia-toc-01-chinh-dien.png) | [D054 · Gia chủ râu bạc](04-Nguoi-pham/09-nha-kha-gia/D054-gia-chu-rau-bac.png) · [V078 · Lư đồng ba chân](07-Phap-khi-va-vat-pham/09-le-nghi/V078-lu-dong-ba-chan.png) · [V041 · Ngọc bội đồng tâm](07-Phap-khi-va-vat-pham/04-an-va-lenh-bai/V041-ngoc-boi-dong-tam.png) |
| [C005 · Nhà dân nghèo có giường màn](05-Boi-canh/04-nha-dan/C005-nha-dan-ngheo-co-giuong-man-01-tu-cua.png) | [D005 · Thiếu phụ áo vá](04-Nguoi-pham/04-lang-xom/D005-thieu-phu-ao-va.png) · [D024 · Ông lão chống gậy](04-Nguoi-pham/04-lang-xom/D024-ong-lao-chong-gay.png) · [V052 · Bộ bình đan nắp nâu](07-Phap-khi-va-vat-pham/06-binh-va-tui/V052-bo-binh-dan-nap-nau.png) |
| [C051 · Phòng luyện đan](05-Boi-canh/08-tien-mon/C051-phong-luyen-dan-01-tu-cua.png) | [P015 · Đan Nhụy áo trắng](01-Trang-phuc/04-Do-va-son/P015-dan-nhuy-ao-trang-01.png) · [V002 · Mười kiểu đan lô](07-Phap-khi-va-vat-pham/02-luyen-dan/V002-muoi-kieu-dan-lo.png) · [V009 · Linh thảo nhiều hệ](07-Phap-khi-va-vat-pham/05-duoc-lieu/V009-linh-thao-nhieu-he-01-la-va-hoa.png) |

C003 cho thấy nơi trữ và cân dược liệu bên trong hiệu thuốc. Có thể kết hợp với C052, dược viên, và C051, phòng luyện đan. Tham khảo [bản gốc phía sau quầy](https://www.99scw.cn/changjing/100828.html).

## Pháp tướng và chiêu thức

| H002 · Thiên thủ kim thân | H004 · Kim Phật và rồng hộ pháp | H017 · Song long băng hỏa |
| --- | --- | --- |
| ![Thiên thủ kim thân](06-Phap-tuong-va-chieu-thuc/01-phap-tuong/H002-thien-thu-kim-than-02-toan-hinh.png) | ![Kim Phật và rồng hộ pháp](06-Phap-tuong-va-chieu-thuc/01-phap-tuong/H004-kim-phat-va-rong-ho-phap-02-toan-hinh.png) | ![Song long băng hỏa](06-Phap-tuong-va-chieu-thuc/02-linh-anh/H017-song-long-bang-hoa.gif) |

Trong thư viện, mở một mẫu H rồi nhấn **Phát**, đổi tốc độ và dùng thanh trượt để xem từng khung. Mẫu đứng yên khi mới mở. Một số đoạn có ánh sáng nhấp nháy. Các mã H001, H002, H003 và H004 có cả ảnh động và ảnh tĩnh. Cả 100 thẻ H có tổng cộng 2.200 khung ảnh.

| Mẫu | Chi tiết | Nguồn |
| --- | --- | --- |
| [H001 · Bảy hư ảnh pháp thân](06-Phap-tuong-va-chieu-thuc/01-phap-tuong/H001-bay-hu-anh-phap-than-01-bang-dong.gif) | Bảy bóng người từ kim quang đến tím sẫm trên một bảng. So vòng sáng sau đầu, dáng tay và bệ sáng dưới chân. | [虚影法身](https://www.99scw.cn/texiao/10444.html) |
| [H002 · Thiên thủ kim thân](06-Phap-tuong-va-chieu-thuc/01-phap-tuong/H002-thien-thu-kim-than-01-hien-than.gif) | Tia vàng dựng lên từ một điểm dưới chân. Vành tay xòe dần như nan quạt, vẫn rõ sau khi trận đồ đã tắt. | [千手佛](https://www.99scw.cn/texiao/9609.html) |
| [H005 · Song ảnh trong khói tím](06-Phap-tuong-va-chieu-thuc/01-phap-tuong/H005-song-anh-trong-khoi-tim-01-chuyen-dong.gif) | Hai bóng tím trồi khỏi một đám sương thấp. Tay áo vươn ra trước khi phần thân dưới kịp thành hình. | [两个虚影战斗](https://www.99scw.cn/texiao/9635.html) |
| [H025 · Các tầng thánh liên](06-Phap-tuong-va-chieu-thuc/03-lien-hoa/H025-cac-tang-thanh-lien-01-bang-dong.gif) | Một bảng nhiều đài sen từ cánh mọc thẳng đến xòe sát mặt đất. Nhìn vào phần nhụy để phân biệt lõi lửa với lõi ngọc. | [圣莲花](https://www.99scw.cn/texiao/10250.html) |
| [H054 · Linh phù bốc lửa](06-Phap-tuong-va-chieu-thuc/06-phong-an/H054-linh-phu-boc-lua.gif) | Đường sáng hình chữ nhật ôm nét phù ở giữa. Lửa men theo cạnh giấy, vẫn để đọc rõ dáng chữ. | [禁锢符咒](https://www.99scw.cn/texiao/9530.html) |
| [H065 · Cột sáng phá cảnh](06-Phap-tuong-va-chieu-thuc/08-tu-luyen/H065-cot-sang-pha-canh.gif) | Bụi sáng dưới chân dâng thành cột trắng phớt hồng xuyên lên cao. Nhìn khung cuối để thấy phần ngọn tan trước chân. | [突破光柱](https://www.99scw.cn/texiao/10494.html) |
| [H086 · Lôi kiếp phân nhánh](06-Phap-tuong-va-chieu-thuc/11-thien-tuong/H086-loi-kiep-phan-nhanh.gif) | Một nhánh sét xanh trắng chạm đất trước rồi tách thêm nhiều nhánh hai bên. Ánh xanh còn hắt sát nền sau tia chính. | [AN格式素材，雷霆万钧](https://www.99scw.cn/texiao/3922.html) |
| [V001 · Ngọc giản hai màu](07-Phap-khi-va-vat-pham/01-phap-khi/V001-ngoc-gian-hai-mau.png) | Hai thẻ dài xanh ngọc và lam nhạt cùng chạm hoa văn ở đầu. Mặt thẻ để trống nhiều hơn phần viền. | [玉简](https://www.99scw.cn/daoju/197832.html) |
| [V002 · Mười kiểu đan lô](07-Phap-khi-va-vat-pham/02-luyen-dan/V002-muoi-kieu-dan-lo.png) | Cùng dáng lò ba chân nhưng đổi màu men, quai và nóc. So khoảng hở dưới bụng lò và hoa văn quanh nắp. | [炼丹炉](https://www.99scw.cn/daoju/102133.html) |
| [V003 · Hợp Hoan Linh](07-Phap-khi-va-vat-pham/01-phap-khi/V003-hop-hoan-linh.gif) | Hai chuông lam đậm treo chung một vòng. Khoen vàng và đôi hạt ngọc nhỏ ở đáy rất dễ nhận ra khi nhìn nghiêng. | [合欢铃](https://www.99scw.cn/daoju/197824.html) |
| [K001 · Trâm hoa ngọc rủ hạt](08-Toc-va-phu-kien/01-tram-va-thoa/K001-tram-hoa-ngoc-ru-hat.png) | Cánh hoa xanh nhạt bám sát gốc trâm đen. Hai hạt ngọc rủ thấp hơn cánh hoa, đi theo chuyển động của búi tóc. | [发簪](https://www.99scw.cn/daoju/102106.html) |
| [K003 · Song kế cài chùm đỏ](08-Toc-va-phu-kien/02-bui-toc/K003-song-ke-cai-chum-do.png) | Hai búi đặt lệch ra sau thái dương, chừa mái rủ mềm ở trán. Góc sau cho thấy nhánh trâm và hai dải tóc ngắn. | [双髻古风少女（三视角）](https://www.99scw.cn/renwu/197641.html) |
| [K004 · Phát quan vàng dựng cao](08-Toc-va-phu-kien/03-quan-va-mien/K004-phat-quan-vang-dung-cao.png) | Miếng quan vàng thu dần ở đỉnh, đứng thẳng trên phần tóc vấn. Cả lớp tóc dưới xõa tự nhiên đến thắt lưng. | [古装男](https://www.99scw.cn/renwu/11281.html) |
| [K005 · Dải son buộc nửa tóc](08-Toc-va-phu-kien/04-day-buoc/K005-dai-son-buoc-nua-toc.png) | Tóc trên đỉnh gom ra sau bằng nút đỏ nhỏ. Hai dải mảnh len giữa lớp tóc đen và rủ qua vai xuống lưng. | [古风扇（三视角）](https://www.99scw.cn/renwu/101029.html) |

## Giữ ghi chú và tra nguồn

Đánh dấu yêu thích hoặc viết trong ô **Ghi chú cho truyện**. Trình duyệt có thể lưu riêng theo nơi mở tệp.

1. Trước khi chuyển máy, đổi thư mục hoặc xóa dữ liệu trình duyệt, chọn **Đã lưu → Sao lưu JSON**. Bản sao gồm mã mẫu, lượt thích và ghi chú của toàn bộ kho, kể cả khi đang lọc.
2. Ở máy mới, chọn **Nhập bản sao JSON** và xem số mục sắp thêm. Mã không có trong kho được báo riêng. Nếu hai ghi chú khác nhau, trình nhập giữ bản trên máy.
3. Chọn **Thêm vào Đã lưu**. Nhập lại cùng bản sao sẽ không nhân đôi dữ liệu.

Giữ riêng tệp JSON vì có thể chứa ghi chú cá nhân. **Xuất danh sách và ghi chú (TXT)** tạo bản để đọc kèm nguồn ảnh. Nhịp diễn trong **Thử biểu cảm** có nút **Xuất CSV** riêng. JSON không lưu nhịp diễn hoặc vị trí căn nét.

### Nguồn tư liệu

- [Hướng dẫn và từ khóa](Doc-toi.txt) có các mã gần với hai nhân vật gốc.
- [Bảng nguồn ảnh](Nguon-anh.csv) ghi 2.011 hàng gồm tên gốc, tên gợi nhớ, đường dẫn và một trang nguồn cho từng ảnh.
- Kho tham khảo gồm [99素材网](https://www.99scw.cn/xiuxian/), [QuDonghua](https://www.qudonghua.com/all), [沙雕素材](https://www.sdsucai.com/) và [Wiki Cổ Tiên Lộ](https://cotienlo.com/wiki/co.html). Ưu tiên hình người đầu lớn trong trang phục cổ phong, bối cảnh 2D và hiệu ứng của dòng hoạt hình tu tiên 沙雕动画.

Ảnh là bản xem trước công khai phục vụ tham khảo cá nhân. Tên cổ và thông tin tu luyện theo wiki. Tên gợi nhớ, cách phân nhóm hình dáng, nghề gợi ý và các cảnh phối do người biên soạn đặt. Hình được chọn theo độ hợp nét, chưa có xác nhận mọi mẫu thuộc một phim hoặc một họa sĩ. Chất lượng ảnh động tùy bản xem trước. Xem điều kiện của từng nguồn trước khi dùng trực tiếp hình trong tác phẩm.
