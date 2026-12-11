# Tuần 10 – Đăng

Nhánh: `t10-Dang` · Chức năng (W3): **Kéo-thả HTML5** – `/drag_and_drop`

Tài liệu selenium-python đã dùng: 3.3 Drag and drop · 7.2 Action Chains · 7.19 Remote WebDriver

## Đã làm

### `test_drag_and_drop.py` (2 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_keo_a_sang_b_bang_action_chains` | `ActionChains(driver).drag_and_drop(cot_a, cot_b).perform()` | Trước khi kéo là ("A", "B"), sau khi kéo hai cột đổi chữ thành ("B", "A"). Chụp ảnh sau khi kéo |
| `test_keo_tha_bang_javascript_hai_lan` | `execute_script` giả lập các sự kiện HTML5 `dragstart → dragenter → dragover → drop → dragend` | Kéo A sang B thì thành ("B", "A"); kéo ngược lại thì trở về ("A", "B") |

Phần tử được tìm bằng `find_element(By.ID, "column-a")` / `"column-b"`, chữ của cột đọc bằng `.text`.
`conftest.py`: dùng lại fixture `driver` và hook tự chụp màn hình khi test lỗi từ tuần 8.

## Nhận xét
- Trang dùng kéo-thả HTML5 (`draggable="true"`). Trước đây `ActionChains.drag_and_drop` không kích hoạt được kéo-thả HTML5; với Chrome và Selenium hiện tại thì chạy được, test PASS.
- Cách thứ hai là chạy JavaScript tạo đúng chuỗi sự kiện `DragEvent` với cùng một `DataTransfer`. Cách này không phụ thuộc trình duyệt có hỗ trợ kéo bằng chuột thật hay không, nên làm phương án dự phòng.
- Kết quả: **2/2 test PASS**.

## Cách chạy
```bash
cd tuan-10/Dang
pytest -v -s
```

## Kết quả
Trong `tuan-10/Dang/anh/`:
- `ket_qua_pytest.txt`: kết quả chạy pytest (2 passed)
- `drag_and_drop_sau_khi_keo.png`: hai cột sau khi kéo (B | A)

## Phần có AI gợi ý (giải thích lại được)
- AI gợi ý đoạn JavaScript giả lập kéo-thả HTML5 bằng `DragEvent` và `DataTransfer`, truyền phần tử vào bằng `arguments[0]`, `arguments[1]`.
