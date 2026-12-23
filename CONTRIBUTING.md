# Đóng góp cho Họa phổ

[Frame viewer API in English](docs/frame-player.md) · [Hướng dẫn sử dụng](README.md)

## Báo lỗi có thể tái hiện

Nêu trình duyệt và phiên bản, cách mở trang, các bước ngắn nhất để lặp lại lỗi, điều bạn mong đợi và điều đã xảy ra. Với thư viện, ghi mã mẫu, góc nhìn hoặc số khung. Ví dụ, mở `index.html#H001`, bấm **Shift + →** và kiểm tra số khung có tăng từ 10 lên 11 hay không.

Nếu lỗi liên quan đến tệp riêng, mô tả định dạng và kích thước trước. Chỉ gửi ví dụ bạn có quyền chia sẻ. Hãy bỏ nội dung cá nhân, đường dẫn trên máy và bản sao ghi chú khỏi báo cáo công khai. Với sai sót về nguồn, ghi mã mẫu, đường dẫn tệp và trang gốc để người duy trì đối chiếu.

## Kiểm tra tại máy

Run from the repository root with Python 3.12. The gallery itself needs only a browser. The first check uses the standard library and works offline.

```sh
python -B -m unittest discover -s tests -v
```

Lệnh trên so khớp tệp và đường dẫn phân biệt hoa thường, bảng nguồn, dữ liệu nhúng, vùng cắt biểu cảm, liên kết cục bộ và bản xuất trình xem. Khi thêm ảnh, giữ đúng thứ tự ảnh trong từng mã. `U518` và `U583` là hai mục chỉ có chữ trên wiki. Ảnh đối chiếu và bảng tổng hợp được kiểm tra riêng với ảnh theo mã.

For browser changes, use a virtual environment. The following setup downloads Playwright and Chromium. Each test opens local files in an isolated, offline profile.

```sh
python -m pip install -r tests/requirements.txt
python -m playwright install --only-shell chromium
python -B tests/browser_checks.py -v
```

Trên Linux có thể cần thêm `--with-deps` khi cài Chromium. Nếu máy đã có Chrome hoặc Edge, có thể đặt biến môi trường `BROWSER_CHANNEL` thành `chrome` hoặc `msedge` và bỏ qua bước tải Chromium. Để thử trên Firefox, chạy `python -m playwright install firefox` rồi đặt `BROWSER_CHANNEL` thành `firefox`. [Workflow kiểm thử](.github/workflows/check.yml) dùng Chromium khi có pull request hoặc thay đổi vào nhánh main.

Để đo chi phí mở **Cổ trùng**, chạy `python -B tests/measure_grid.py`. Có thể truyền hai đường dẫn `index.html` của hai bản đầy đủ để so sánh trên cùng máy. Mỗi bản chạy hai lượt làm nóng rồi đo bảy lần chuyển từ **Mặt nạ** sang **Cổ trùng** ở 1440 × 900. Kết quả gồm số thẻ ban đầu, số phần tử trong lưới, trung vị thời gian xử lý nhấp chuột và thời gian đến lần gọi `requestAnimationFrame` thứ hai. Tốc độ phụ thuộc máy nên phép đo này nằm ngoài điều kiện đạt của CI.

## Khi thay đổi mã

- Sửa trình xem ở khối `script#hoa-pho-player` trong [index.html](index.html). Khối `script#hoa-pho-shell` tạo trang độc lập. [Công cụ xuất](tools/export_player.py) và trình duyệt phải cho hai bản giống nhau từng byte. Tránh đưa tệp xuất hoặc ảnh cá nhân vào repo.
- Khi sửa ghi chú, kiểm tra cả dữ liệu cũ, hai cửa sổ, lỗi lưu trữ và thao tác hủy nhập. Bản sao JSON phiên bản 1 dùng `format` bằng `hoa-pho/saved`. Mỗi phần tử trong `items` có `id`, `favorite` kiểu boolean và `note` kiểu chuỗi. Tệp nhập tối đa 32 MiB, mỗi ghi chú tối đa 3.000 đơn vị UTF-16.
- Khi sửa danh mục, đối chiếu [Nguon-anh.csv](Nguon-anh.csv), khối `script#library` và bảng phụ liên quan. Mô tả thay đổi, lý do và lệnh đã chạy trong pull request. Ghi rõ phần chưa kiểm tra, nhất là quyền sử dụng và liên kết ngoài.
- [MIT](LICENSE) chỉ áp dụng cho mã nguồn gốc trong `index.html` và `Khung-hinh.js`. Ảnh, biểu tượng, dữ liệu và nội dung bên thứ ba, kể cả phần nhúng, nằm ngoài phạm vi này.
