# Giải thích luồng hoạt động và cách tìm hiểu dự án

## 1. Dự án làm gì?

Đây là dự án **kiểm thử giao diện web tự động**, không phải mã nguồn của một
website. Các test dùng Selenium điều khiển Chrome để kiểm tra những chức năng
trên website mẫu The Internet:

`https://the-internet.herokuapp.com`

pytest tìm và chạy các hàm `test_*` trong `tests/`. Các hàm test tạo Page Object,
ra lệnh thao tác trên trình duyệt và so sánh trạng thái thực tế với kết quả mong
đợi bằng `assert`.

## 2. Bức tranh tổng thể

Luồng chính của một test:

```text
pytest tìm test
    -> fixture driver trong conftest.py khởi tạo Chrome/Remote WebDriver
    -> test tạo Page Object và gọi load()
    -> Page Object dùng locator để tìm phần tử, chờ và thao tác
    -> website phản hồi/thay đổi giao diện
    -> test assert trạng thái hoặc nội dung mong đợi
    -> pytest ghi PASSED/FAILED
    -> fixture đóng trình duyệt; nếu test thất bại, hook thử lưu ảnh
```

Ví dụ cụ thể với đăng nhập:

```text
test_valid_login_and_logout
 -> LoginPage(driver).load()
 -> mở /login
 -> sign_in điền username/password, nhấn Submit, chờ URL /secure
 -> test kiểm tra thông báo và trạng thái đăng nhập
 -> sign_out nhấn Logout, chờ URL /login
 -> test kiểm tra thông báo đăng xuất
```

## 3. Vai trò từng phần

### `conftest.py`: tài nguyên và cấu hình pytest dùng chung

- `pytest_addoption` khai báo `--headless` và `--remote-url`.
- `pytest_report_header` in chế độ trình duyệt và vị trí ảnh trong phần đầu kết
  quả.
- Fixture `driver` tạo `ChromeOptions`, chọn Chrome cục bộ hoặc
  `webdriver.Remote`, đặt kích thước cửa sổ, `yield` trình duyệt cho test rồi
  gọi `quit()` để dọn tài nguyên.
- Fixture `screenshot_dir` tạo và trả về thư mục ảnh khi test yêu cầu fixture.
- Hook `pytest_runtest_makereport` kiểm tra giai đoạn `call`; nếu test thất bại
  và còn driver, nó thử lưu ảnh vào `screenshots/failed/` và đính đường dẫn hoặc
  lỗi chụp vào báo cáo.

Fixture `driver` không khai báo `scope`, do đó mặc định pytest tạo và đóng
browser cho từng test. Các test được cô lập tốt hơn, đổi lại chạy toàn suite
tốn thời gian mở nhiều browser.

### `page_objects/base_page.py`: thao tác dùng chung

`BasePage` giữ `driver` và `WebDriverWait`, cung cấp các thao tác cơ bản:

- `open`: điều hướng đến URL.
- `find` / `find_all`: tìm một hoặc nhiều phần tử.
- `wait_visible` / `wait_clickable`: đợi phần tử có thể nhìn thấy hoặc bấm được.
- `click`: đợi có thể bấm rồi mới click.
- `wait_text`: đợi một chuỗi xuất hiện trong phần tử.

Việc dùng explicit wait giúp test đợi điều kiện thực tế thay vì cố định thời
gian `sleep`. Mỗi Page Object cụ thể kế thừa các tiện ích này.

### `page_objects/locators.py`: địa chỉ và cách nhận diện phần tử

Mỗi lớp tập hợp URL và locator của một trang. Locator Selenium thường là bộ đôi
`(By.<chiến_lược>, <giá_trị>)`, ví dụ `(By.ID, "username")`. Tách chúng khỏi
test giúp nhìn ra phần tử đang nhắm tới và sửa locator tại một chỗ.

### `page_objects/*_pages.py`: Page Object Model

- `auth_pages.py`: `LoginPage`, `EntryAdPage`,
  `DisappearingElementsPage`.
- `interaction_pages.py`: `AddRemoveElementsPage`, `ChallengingDOMPage`,
  `ContextMenuPage`, `JavaScriptAlertsPage`, `DragAndDropPage`.
- `scroll_pages.py`: `FloatingMenuPage`, `InfiniteScrollPage`.

Page Object biểu diễn các hành động/truy vấn của trang. Ví dụ, test gọi
`page.add_elements(2)` thay vì tự tìm nút và click lặp lại. Các điều kiện mang
tính kỳ vọng của bài kiểm thử thường được xác nhận ở test; Page Object cung cấp
cách thao tác và lấy trạng thái cần thiết.

`page_objects/__init__.py` xuất các Page Object để test có thể import ngắn gọn
như `from page_objects import LoginPage`.

### `tests/`: kịch bản và tiêu chí chấp nhận

Mỗi file tập trung vào một tính năng. Test mô tả một tình huống, thực hiện hành
động và xác nhận kết quả bằng `assert`. Một số file dùng fixture riêng cho test
trong file hoặc `pytest.mark.parametrize` để chạy cùng một kịch bản với nhiều
đầu vào.

## 4. Danh mục test và ý nghĩa

| File | Hành vi được kiểm tra |
| --- | --- |
| `tests/test_login.py` | Đăng nhập hợp lệ, thông báo, trạng thái đăng nhập và đăng xuất. |
| `tests/test_add_remove_elements.py` | Thêm hai nút Delete, xóa lần lượt, refresh để xác nhận trạng thái ban đầu. |
| `tests/test_challenging_dom.py` | Có ba nút và ID nút thay đổi; hành động edit/delete; canvas có câu trả lời số. |
| `tests/test_context_menu.py` | Nhấp chuột phải vùng hot spot, xác nhận nội dung JavaScript alert. |
| `tests/test_disappearing_elements.py` | Heading/mô tả, các link cố định và Gallery tùy chọn, tải lại, điều hướng Home. |
| `tests/test_drag_and_drop.py` | Trạng thái hai box, kéo đổi nhãn theo cả hai chiều, kéo vào chính nó và refresh. |
| `tests/test_entry_ad.py` | Nội dung modal, đóng bằng nút/underlay, bấm bên trong, trạng thái sau reload/điều hướng. |
| `tests/test_floating_menu.py` | URL/heading/link, vị trí menu khi cuộn lên xuống, click link khi cuộn và ảnh chụp. |
| `tests/test_infinite_scroll.py` | Nội dung ban đầu, không tự tải thêm nếu chưa cuộn, tải thêm qua nhiều lần cuộn, ảnh chụp. |
| `tests/test_javascript_alerts.py` | Alert, confirm accept/dismiss, prompt nhập text/dismiss và nội dung kết quả. |

### Một số kỹ thuật đáng chú ý

- **Explicit wait**: chờ URL, alert, phần tử, nội dung, hoặc trạng thái tải xong.
- **Parametrize**: `test_drag_and_drop.py` chạy cùng kiểm tra kéo thả với cả A sang
  B và B sang A.
- **JavaScript qua WebDriver**: đọc vị trí/chiều cao trang và cuộn trang; trong
  Entry Ad còn chờ modal ẩn và yêu cầu jQuery không còn request đang hoạt động.
- **Chống trạng thái bất ổn**: infinite scroll chờ số đoạn văn ổn định; floating
  menu chờ vị trí ổn định và bỏ qua stale element trong lúc kiểm tra.
- **Kiểm tra canvas**: Challenging DOM lấy chuỗi `canvas.strokeText(...)` từ
  source trang để đọc giá trị được vẽ, vì chữ vẽ trên canvas không phải text DOM
  thông thường.
- **Lưu screenshot**: một số test xác nhận file có dữ liệu PNG; hook trong
  `conftest.py` chụp ảnh khi test lỗi.

## 5. Cách đọc dự án từng bước

Đọc theo thứ tự dưới đây để nối được “test yêu cầu gì” với “browser thực hiện
gì”, thay vì đọc file rời rạc:

1. **Đọc `README.md` và `HUONG_DAN_CHAY.md`**  
   Nắm mục tiêu, dependency, lệnh chạy và cách xem kết quả.
2. **Đọc `conftest.py`**  
   Trả lời: ai tạo browser, khi nào đóng, tham số CLI nào được hỗ trợ, ảnh lỗi
   lưu ở đâu?
3. **Đọc `page_objects/base_page.py`**  
   Hiểu các thao tác cơ bản và cách explicit wait hoạt động.
4. **Đọc một test nhỏ trước**, chẳng hạn `tests/test_login.py`  
   Đánh dấu từng dòng: khởi tạo page, hành động, assertion.
5. **Theo lời gọi vào Page Object**  
   Từ `LoginPage` trong `auth_pages.py`, lần lượt xem `load`, `sign_in`,
   `message`, `is_logged_in`, `sign_out`. Xác định mỗi bước gọi helper nào của
   `BasePage`.
6. **Tra locator tại `page_objects/locators.py`**  
   Với từng `find`/`click`, xác định locator trỏ tới URL hoặc phần tử nào.
7. **So sánh một nhóm test đơn giản và một nhóm bất đồng bộ**  
   Ví dụ Add/Remove để hiểu click/assert; sau đó đọc Infinite Scroll hoặc
   Floating Menu để hiểu cuộn, đợi nội dung và JavaScript.
8. **Đọc các kỹ thuật đặc thù**  
   JavaScript alerts, drag-and-drop, modal, canvas cho thấy Selenium xử lý nhiều
   kiểu tương tác khác nhau.
9. **Chạy một test, rồi chạy một nhóm liên quan**  
   Thử `python -m pytest -v tests\test_login.py`, quan sát browser và báo cáo;
   sau đó chạy toàn bộ suite để thấy fixture áp dụng lặp lại ra sao.
10. **Tự giải thích lại không nhìn tài liệu**  
    Với mỗi file, trả lời: nó thuộc lớp nào, đầu vào là gì, hành động gì xảy ra,
    dữ liệu nào được xác nhận, và lỗi sẽ được báo/chụp như thế nào.

## 6. Khung trả lời khi được hỏi về dự án

Có thể trình bày ngắn gọn theo thứ tự:

1. **Mục đích**: kiểm thử chức năng giao diện website mẫu bằng Python, pytest,
   Selenium.
2. **Kiến trúc**: pytest thu thập test; `conftest.py` cấp browser và cấu hình;
   Page Object đóng gói thao tác; `locators.py` tập trung selector; thư mục
   `tests/` giữ kịch bản và assertion.
3. **Luồng một test**: pytest gọi fixture tạo browser → test mở Page Object →
   Page Object tìm và thao tác phần tử, có explicit wait → test assert kết quả →
   fixture đóng browser; hook chụp ảnh nếu test thất bại.
4. **Phạm vi**: login, thao tác thêm/xóa, DOM/canvas, context menu, link biến
   mất, drag-and-drop, modal, floating menu, infinite scroll và JavaScript
   alerts.
5. **Cách chạy**: cài `pytest`/`selenium`, sau đó
   `python -m pytest -v`; `--headless` chạy ngầm, `--remote-url` chọn Selenium
   Grid.
6. **Giới hạn**: test phụ thuộc website bên ngoài và kết nối Internet; hành vi
   hoặc tốc độ website có thể thay đổi. Riêng link bật lại Entry Ad được kiểm
   tra còn hiện diện, không kiểm tra mở lại modal vì endpoint hiện trả HTTP 404.

## 7. Câu hỏi thường gặp và cách trả lời

**Tại sao dùng Page Object Model?**  
Để tách kịch bản kiểm thử khỏi chi tiết locator/thao tác trang, tái sử dụng hành
động và giúp test dễ đọc. Locator thay đổi thì thường sửa trong locator/Page
Object thay vì mọi test.

**`conftest.py` làm gì?**  
pytest tự nạp file này để dùng cấu hình/fixture chung. Ở đây nó thêm tùy chọn
CLI, cấp WebDriver, in thông tin chế độ chạy và thử chụp ảnh khi test thất bại.

**Test có kiểm tra giao diện bằng mắt không?**  
Không. Selenium đọc DOM/trạng thái trình duyệt và tương tác; các assertion trong
test so sánh những giá trị cụ thể như text, URL, số phần tử, vị trí hoặc trạng
thái hiển thị.

**Tại sao cần wait?**  
Website có thể tải hoặc cập nhật bất đồng bộ. Explicit wait đợi điều kiện đúng
trong một khoảng thời gian giới hạn, giảm lỗi do thao tác quá sớm mà không làm
mọi bước phải chờ một khoảng cố định.

**Test chạy ở đâu và có cần server của dự án không?**  
Test điều khiển browser trên máy hoặc Selenium Grid, nhưng trang được kiểm thử
là website bên ngoài. Repository này không chứa backend/frontend cần khởi động.

**Khi test lỗi thì xem gì trước?**  
Đọc tên test, traceback và assertion trước; sau đó xem screenshot
`screenshots/failed/` nếu có. Kiểm tra thêm URL/locator, kết nối và website đích.

**Có thể thêm test mới như thế nào?**  
Tạo hàm `test_*` trong `tests/`, dùng fixture `driver`, tạo hoặc bổ sung Page
Object/locator tương ứng, thực hiện một hành vi rồi assert kết quả quan sát được.
