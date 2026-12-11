# Tuần 11 – Đăng

Nhánh: `t11-Dang` · Chức năng: **Page Object cho Đăng nhập + 5 chức năng (T6–T10), chạy ổn định 3 lần liên tiếp**

Tài liệu: selenium-python mục 6.1 Test case · 6.2 Page object classes · 6.3 Page elements · 6.4 Locators

## Đã làm

Làm đúng theo 4 file của tài liệu, thêm `conftest.py` cho pytest:

| File | Mục tài liệu | Nội dung |
|---|---|---|
| `locators.py` | 6.4 | Tất cả locator, mỗi trang một lớp, mỗi locator là tuple `(By, giá trị)` |
| `element.py` | 6.3 | `BasePageElement`: ô nhập dạng descriptor, gán = gõ chữ, đọc = lấy `value` (có `WebDriverWait`) |
| `page.py` | 6.2 | `BasePage` (giữ driver + `WebDriverWait(driver, 10)`), `LoginPage`, `SecurePage` và 9 lớp `<Trang>Page` |
| `test_tuan11.py` | 6.1 | 13 test, chỉ gọi hàm của Page rồi `assert`, không có `By`/`find_element` |
| `conftest.py` | – | pytest fixture `driver`, `login_page`; hook chụp ảnh test lỗi gắn vào báo cáo HTML |

Các trang đưa vào Page Object:

| Tuần | Chức năng | Lớp Page | Test |
|---|---|---|---|
| – | Đăng nhập | `LoginPage`, `SecurePage` | đăng nhập đúng, sai (2 bộ `parametrize`), đăng xuất |
| T6 | Xác định phần tử khó | `AddRemoveElementsPage`, `ChallengingDomPage` | thêm/xoá nút; id nút đổi sau khi bấm |
| T7 | Hộp thoại JS & chuột phải | `JavaScriptAlertsPage`, `ContextMenuPage` | JS Alert; chuột phải hiện alert |
| T8 | Cuộn trang & chụp màn hình | `InfiniteScrollPage`, `FloatingMenuPage` | cuộn tải thêm đoạn văn; menu nổi vẫn trong màn hình (chụp ảnh) |
| T9 | Phần tử lúc có lúc không | `EntryAdPage`, `DisappearingElementsPage` | quảng cáo hiện rồi đóng được; 4 link cố định luôn có |
| T10 | Kéo-thả | `DragAndDropPage` | kéo A sang B, hai cột đổi chỗ |

## Nhận xét

Tuần này em không viết thêm chức năng mới. Em gom lại các trang đã test từ tuần 6 đến tuần 10, cộng thêm trang đăng nhập, rồi viết lại theo mô hình Page Object. Trước đây mỗi file test tự gọi `find_element` và tự ghi locator ngay trong test, nên nếu trang web đổi id của một nút thì em phải đi sửa ở nhiều chỗ. Bây giờ locator nằm hết trong `locators.py`, thao tác với trang nằm trong `page.py`, còn file test chỉ gọi hàm rồi `assert`. Khi đọc lại test, em thấy nó giống như đang mô tả hành vi của người dùng, ví dụ `login_page.dang_nhap_thanh_cong(...)` rồi kiểm tra tiêu đề, dễ hiểu hơn nhiều so với trước.

Phần em thấy khó nhất là `element.py` (mục 6.3). Lúc đầu em không hiểu tại sao viết `login_page.ten_dang_nhap = "tomsmith"` lại gõ được chữ vào ô nhập. Sau khi tìm hiểu, em biết đây là descriptor của Python: khi gán giá trị thì Python tự gọi `__set__`, khi đọc thì gọi `__get__`. Em để việc chờ ô nhập hiện ra, xoá chữ cũ và gõ chữ mới vào trong `__set__`, nhờ vậy code ở `LoginPage` rất gọn.

Để chạy ổn định 3 lần liên tiếp, em không dùng `time.sleep` mà để mọi hàm `tim`, `bam`, `lay_chu` trong `BasePage` đều chờ bằng `WebDriverWait`. Chỗ em phải chú ý nhất là trang Challenging DOM: bấm nút xong thì trang vẽ lại nút mới, nếu tìm lại ngay thì có thể vẫn lấy phải nút cũ. Vì vậy em chờ nút cũ "stale" bằng `EC.staleness_of` rồi mới tìm lại, trang Add/Remove Elements khi xoá nút cũng làm tương tự. Em cũng cho các hàm trả về trang tiếp theo, ví dụ đăng nhập thành công trả về `SecurePage`, đăng xuất trả về `LoginPage`, nên luồng test đi từ trang này sang trang khác rất tự nhiên.

Ban đầu em chia ra nhiều thư mục `pages/`, `tests/` và nhiều file nhỏ, nhưng thấy rườm rà nên em gộp lại đúng 4 file như tài liệu cho dễ theo dõi. Mỗi trang em chỉ giữ 1–2 test đại diện, vì mục tiêu của tuần này là chứng minh Page Object dùng được cho tất cả các trang chứ không phải viết lại toàn bộ test các tuần trước. Kết quả là 13/13 test đạt ở cả 3 lần chạy, mỗi lần khoảng một phút rưỡi, có báo cáo HTML cho từng lần. Nếu test nào lỗi thì hook trong `conftest.py` sẽ tự chụp màn hình và gắn ảnh vào báo cáo để em xem lại.

## Cách chạy

```powershell
pip install selenium pytest pytest-html
cd tuan-11/Dang
pytest test_tuan11.py -v --html=bao_cao/lan_1.html --self-contained-html
```
Chạy lệnh trên 3 lần (đổi `lan_1` → `lan_2`, `lan_3`).

## Kết quả

**13/13 PASS ở cả 3 lần chạy liên tiếp:** lần 1: 99 giây, lần 2: 91 giây, lần 3: 91 giây.

- `bao_cao/lan_1.html`, `lan_2.html`, `lan_3.html`: báo cáo HTML của 3 lần chạy
- `anh/t08_menu_noi_khi_cuon.png`: ảnh do test T8 chụp

## Phần có AI gợi ý (giải thích lại được)

- Viết `BasePageElement` dạng descriptor (`__set__`/`__get__`) theo mục 6.3.
- Gắn ảnh lỗi vào báo cáo HTML bằng `pytest_html.extras.png` trong hook `pytest_runtest_makereport`.
- Dùng `EC.staleness_of` để chờ nút cũ bị thay ở trang Challenging DOM.
