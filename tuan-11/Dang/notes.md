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

**WebDriverWait:** mọi thao tác tìm/bấm trong `BasePage` đều chờ, không dùng `sleep`. Ở T6, bấm nút xong trang vẽ lại nút mới nên chờ nút cũ bằng `EC.staleness_of` rồi mới tìm lại.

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
