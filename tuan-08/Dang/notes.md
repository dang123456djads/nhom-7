# Tuần 8 – Đăng

Nhánh: `t08-Dang` · Chức năng (W3): **Cuộn trang & chụp màn hình** – `/infinite_scroll`, `/floating_menu`

Tài liệu selenium-python đã dùng: 8.3 Scroll · 8.7 Screenshot · 7.19 Remote WebDriver · 7.20 WebElement

## Đã làm

### Bài 1 – `test_infinite_scroll.py` (2 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_cuon_xuong_tai_them_noi_dung` | `execute_script("window.scrollTo(...)")` cuộn xuống đáy 3 lần | Mỗi lần cuộn có thêm 1 đoạn văn (`find_elements` đếm `.jscroll-added` tăng từ 1 lên 4), `pageYOffset > 0`, `current_url` không đổi. Chụp toàn trang (`save_screenshot`) và chụp riêng đoạn văn cuối (`element.screenshot`) |
| `test_cuon_len_dau_trang` | Cuộn xuống rồi `scrollTo(0, 0)` | Vị trí cuộn về 0, tiêu đề "Infinite Scroll" `is_displayed()` |

### Bài 2 – `test_floating_menu.py` (2 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_menu_luon_hien_khi_cuon` | Cuộn xuống cuối trang (khoảng 4700px) | Menu vẫn `is_displayed()` và vẫn nằm trong vùng nhìn thấy (`getBoundingClientRect().top` từ 0 đến chiều cao cửa sổ). Chụp toàn trang và chụp riêng menu |
| `test_bam_link_trong_menu_sau_khi_cuon` | Cuộn xuống giữa trang, bấm News / Contact / About | Menu có đủ 4 link, `current_url` đổi thành `#news`, `#contact`, `#about` |

### `conftest.py` – fixture và hook pytest
- Fixture `driver`: mở Chrome trước mỗi test, `quit()` sau mỗi test.
- **Hook `pytest_runtest_makereport`**: sau mỗi test, nếu test **FAIL** thì tự gọi `save_screenshot` và lưu ảnh `anh/LOI_<tên test>.png`. Hook đã được thử thật: lần chạy đầu, bài infinite scroll bị lỗi Timeout và hook chụp lại đúng màn hình lúc lỗi. Sau khi sửa lỗi, em đã xóa ảnh lỗi đó.

## Nhận xét
- Selenium không có lệnh "cuộn" riêng, phải chạy JavaScript qua `driver.execute_script()`. Hàm này còn **trả về giá trị** (ví dụ `return window.pageYOffset`) để kiểm tra vị trí cuộn. Muốn truyền phần tử vào JS thì dùng `arguments[0]` (ví dụ `scrollIntoView`, `getBoundingClientRect`).
- **Lỗi gặp phải với cuộn vô tận:** lúc đầu em cuộn một lần rồi chờ số đoạn tăng lên. Khối mới được chèn vào ngay nhưng chưa có chữ (hiện "Loading..."), nên trang chưa cao thêm. Lần cuộn sau không chạm đáy mới, trang không tải tiếp và test bị Timeout. Cách sửa: trong điều kiện của `WebDriverWait`, mỗi lần kiểm tra lại cuộn xuống đáy một lần nữa. Sau khi sửa, test chạy ổn định qua nhiều lần chạy liên tiếp.
- Tương tự, khi chụp "đoạn cuối" phải bỏ qua khối còn đang "Loading...", nếu không ảnh chỉ chụp được chữ Loading.
- `save_screenshot()` chụp phần cửa sổ đang nhìn thấy, còn `WebElement.screenshot()` chỉ chụp đúng vùng của phần tử. Cách thứ hai phù hợp để làm bằng chứng cho từng phần tử, ví dụ ảnh menu nổi.
- `is_displayed()` chỉ cho biết phần tử không bị ẩn, chưa chứng minh nó nằm trong vùng nhìn thấy. Vì vậy với menu nổi, em kiểm tra thêm vị trí `getBoundingClientRect().top` sau khi đã cuộn gần 4700px: menu vẫn ở khoảng 70px từ mép trên cửa sổ.
- Bấm link trong menu chỉ đổi phần neo `#...` của `current_url`, trang không tải lại.
- Kết quả: **4/4 test PASS**.

## Cách chạy
```bash
cd tuan-08/Dang
pytest -v -s
```
Chạy không hiện cửa sổ trình duyệt (PowerShell): `$env:HEADLESS="1"; pytest -v -s`

## Kết quả
Ảnh trong `tuan-08/Dang/anh/`:
- `KQ_test_infinite_scroll.png`, `KQ_test_floating_menu.png`: kết quả chạy pytest (2 passed + 2 passed)
- `infinite_scroll_sau_khi_cuon.png`: chụp trang sau khi cuộn 3 lần (`save_screenshot`)
- `infinite_scroll_doan_cuoi.png`: chụp riêng đoạn văn cuối (`element.screenshot`)
- `floating_menu_sau_khi_cuon.png`: menu vẫn nổi ở đầu màn hình khi đã cuộn tới cuối trang
- `floating_menu_phan_tu_menu.png`: chụp riêng menu

## Phần có AI gợi ý (giải thích lại được)
- AI gợi ý dùng `getBoundingClientRect().top` để chứng minh menu nằm trong vùng nhìn thấy, thay vì chỉ dùng `is_displayed()`.
- AI gợi ý viết hook `pytest_runtest_makereport` (dạng `hookwrapper`) để lấy kết quả test và tự chụp màn hình khi FAIL. Driver lấy từ `item.funcargs["driver"]`.
- AI giúp tìm nguyên nhân lỗi Timeout của cuộn vô tận (khối "Loading..." chưa làm trang cao thêm) và cách cuộn lại ngay trong điều kiện chờ.
