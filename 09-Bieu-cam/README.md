# Biểu cảm, mắt và khẩu hình

**140 bảng · 287 ảnh xem trước · 14 nhóm** trong dòng hoạt hình hài tu tiên 沙雕修仙动画.

[Tra 256 nét theo cảm xúc, PDF 19 trang](../Xem-nhanh/So-tra-256-net-mat.pdf) · [Tất cả ảnh và nguồn](Phan-loai.csv) · [Vùng mặt, mắt, miệng](Chi-tiet-net.csv) · [Thư viện chính](../)

## Bắt đầu từ vai diễn

| Nam tu lạnh lùng · E002 | Nữ tu mắt lam · E003 | Vai hài · E039 |
| --- | --- | --- |
| [![Mắt phượng của thiếu hiệp](01-mat-va-may/E002-mat-phuong-cua-thieu-hiep-01-chinh-dien.png)](01-mat-va-may/E002-mat-phuong-cua-thieu-hiep-01-chinh-dien.png) | [![Mí son và đồng tử lam](01-mat-va-may/E003-mi-son-va-dong-tu-lam-01-chinh-dien.png)](01-mat-va-may/E003-mi-son-va-dong-tu-lam-01-chinh-dien.png) | [![Đôi mày biến hóa](04-net-mat-roi/E039-doi-may-bien-hoa-01-chinh-dien.png)](04-net-mat-roi/E039-doi-may-bien-hoa-01-chinh-dien.png) |

Mở **index.html → Biểu cảm** trong bản đã giải nén. Dùng bộ lọc **Thành phần** để phân biệt ngũ quan rời với đầu liền tóc. **Góc mặt** chọn ảnh chính diện, chếch hoặc nghiêng. **Có vùng trong suốt** giúp tìm bảng có thể đặt lên nền khác. Tên gọi, vai, tuổi và cảm xúc là nhãn gợi ý theo hình.

| Nhóm | Mã bảng | Bảng | Ảnh | Dùng để tra |
| --- | --- | ---: | ---: | --- |
| [Mắt và mày](01-mat-va-may/) | E001 - E012 | 12 | 25 | Mắt phượng, mắt hạnh, mày kiếm, chớp mi |
| [Sắc đồng tử](02-sac-dong-tu/) | E013 - E024 | 12 | 21 | Tròng tím, đỏ, lam, lục, nâu và điểm sáng |
| [Miệng và má](03-mieng-va-ma/) | E025 - E036, E133 - E134 | 14 | 18 | Mím môi, nói, cười lệch, má ửng, cắn răng |
| [Nét mặt rời](04-net-mat-roi/) | E037 - E048 | 12 | 21 | Nhiều trạng thái mắt, mũi và môi trên cùng một bảng |
| [Chân dung](05-chan-dung/) | E049 - E060 | 12 | 36 | Đầu liền tóc của thiếu niên và nữ tu |
| [Già và trẻ](06-gia-va-tre/) | E061 - E072 | 12 | 32 | Trưởng bối, người trung niên và trẻ nhỏ |
| [Diễn xuất](07-dien-xuat/) | E073 - E080 | 8 | 14 | Cách một nhân vật chuyển từ cười sang khóc |
| [Hài và meme](08-hai-va-meme/) | E081 - E088 | 8 | 18 | Gấu trúc, nét chế, mày và miệng phóng đại |
| [Tà khí](09-ta-khi/) | E089 - E092 | 4 | 8 | Huyết đồng, nụ cười tà và bóng phủ mắt |
| [Lệ và mồ hôi](10-le-va-mo-hoi/) | E093 - E104 | 12 | 31 | Ngấn lệ, khóc trào, giọt mồ hôi, vạch trán |
| [Dấu phản ứng](11-dau-phan-ung/) | E105 - E120 | 16 | 39 | Nổi giận, ngơ ngác, choáng váng, ngủ gật |
| [Đầu rời và góc nghiêng](12-dau-roi-va-goc-nghieng/) | E121 - E125 | 5 | 6 | Phôi đầu, góc ngang và những kiểu tóc khác |
| [Biểu cảm theo lứa tuổi](13-bieu-cam-theo-lua-tuoi/) | E126 - E132 | 7 | 9 | Các dãy khung theo tuổi và kiểu đầu |
| [Bảng chọn nét](14-bang-chon-net/) | E135 - E140 | 6 | 9 | Ảnh chụp cửa sổ chọn khung tại nguồn |

## Đọc đúng mã bảng và mã nét

- **E002** là một bảng có ba ảnh theo góc mặt. **E002-15** là nét “Lệ rơi hai má” trên ảnh đầu của bảng đó. Có 256 nét được đánh dấu từ 17 bảng PNG. Mỗi nét có một cảm xúc chính, một kiểu mắt và một khẩu hình. Bộ lọc ở cấp bảng liệt kê nhiều trạng thái có thể xuất hiện cùng nhau.
- **Phan-loai.csv** có một dòng cho mỗi tệp, gồm tên, nhóm, góc mặt, kích thước, số khung, loại nền, tên gốc, định dạng được trang nguồn nêu và đường dẫn.
- **Chi-tiet-net.csv** chỉ vị trí ba vùng quan sát trên ảnh gốc. Mỗi vùng gồm X, Y, rộng, cao tính bằng pixel, gốc ở góc trên trái, chiều dương sang phải và xuống dưới. Vùng hình chữ nhật đôi khi có cả mày, má hồng hoặc nước mắt đi kèm. Đường dẫn tệp trong hai bảng được tính từ thư mục này.

## Tra khi dựng một cảnh

1. Với cùng một vai, bắt đầu từ một mã bảng. Ví dụ **E002-01 → E002-08 → E002-28 → E002-29** cho lúc một tu sĩ bình thản, sinh nghi, co đồng tử rồi hiện huyết đồng.
2. Mở **Thử biểu cảm**, chọn **Cả mặt**, **Mắt và mày** hoặc **Miệng**. Có 12 nhóm cảm xúc, 11 kiểu mắt và 11 khẩu hình. Có thể kết hợp “Nhắm hai mắt” với “Cười mím”. Nhãn khẩu hình mô tả hình dáng, chưa gán âm tiết tiếng Việt.
3. Ảnh ghép trên 24 nhân vật chỉ để xem nhanh tỉ lệ. Một số mẫu như **P073** còn hơi nhỏ và thấp. **Cận mặt** giúp xem rõ hơn. Kéo hoặc dùng **Căn nét** để lưu vị trí riêng trong trình duyệt.
4. Thanh **Nhịp diễn** ghi số khung giữ mỗi nét. **Thêm nhịp** nối một nét vào cuối, **Thay nét** cập nhật nhịp đang chọn. **Xuất CSV** giữ mã, thời gian và nguồn cho tối đa 12 nhịp. Khung đếm từ 1. Dịch chuyển X và Y dùng hệ tọa độ chân dung quy về 960 × 540. Tệp xuất chứa thông tin dàn cảnh, không chứa hình.
5. Để xem chuyển động thật của nguồn, chọn **Ảnh động** trong mục **Biểu cảm**. Bấm **Phát** hoặc giữ Shift và dùng mũi tên để xem từng khung. Có 66 ảnh động, tổng cộng 1.278 khung. Cả 66 đều có nền liền. Trong 221 ảnh tĩnh, 184 có vùng trong suốt. Một bảng trong suốt có thể chứa nhiều nét chung một ảnh.

## Từ khóa và nguồn

| Muốn tìm | Gõ tiếng Trung |
| --- | --- |
| Hoạt hình hài tu tiên | 沙雕修仙动画 表情素材 |
| Ngũ quan, dáng mắt, chớp mi | 沙雕动画 五官素材 · 眼部动作模板 眨眼 |
| Nét nam và nữ nhiều góc | 帅气男表情 正面 侧面 · 万能女表情 三视角 |
| Miệng khi nói | 沙雕动画 嘴型 口型素材 |
| Trẻ nhỏ và trưởng bối | 萌娃表情 · 中年妇女表情 · 老人表情 |
| Mặt chế, tà hóa | 熊猫头 夸张表情 · 诡异表情 恐怖表情 |
| Hiệu ứng phụ và bảng khung | 流汗 流泪 生气符号 · 表情帧选择器 |

Các ảnh là bản xem trước từ [99素材网](https://www.99scw.cn/biaoqing/) và [QuDonghua](https://www.qudonghua.com/all), cùng dòng đồ họa với kho phục trang. Chưa có xác nhận tất cả thuộc cùng một phim. Nhiều bản xem trước nhỏ hoặc đã nén. Một số tên gốc có chữ “động” nhưng tệp xem trước chỉ có một khung. Việc phân loại động và tĩnh dựa vào dữ liệu trong tệp.

**Trước khi dùng trực tiếp trong phim**, mở liên kết nguồn của từng ảnh để kiểm tra điều kiện sử dụng và lấy bản dựng phù hợp. Ví dụ, [trang gốc của E002](https://www.99scw.cn/renwu/9115.html) ghi quyền thương mại cho hội viên năm hoặc vĩnh viễn. Kho này không kèm tệp dự án FLA, lớp vẽ gốc hoặc giấy phép sử dụng thương mại.
