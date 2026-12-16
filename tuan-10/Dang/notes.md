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

Tuần này em làm trang Drag and Drop, có hai cột A và B, kéo cột này thả sang cột kia thì hai cột đổi chữ cho nhau. Em tìm hiểu thì biết trang này dùng kéo-thả HTML5 (`draggable="true"`). Trước đây Selenium dùng `ActionChains.drag_and_drop` thường không kích hoạt được kiểu kéo-thả này. Tuy vậy, khi em thử với Chrome và Selenium bản hiện tại thì `ActionChains(driver).drag_and_drop(cot_a, cot_b).perform()` vẫn chạy được, hai cột đổi từ A | B thành B | A.

Để chắc chắn test vẫn chạy được nếu cách trên không hoạt động trên máy khác, em làm thêm cách thứ hai là dùng `execute_script` chạy JavaScript. Đoạn JavaScript tạo lần lượt các sự kiện `dragstart`, `dragenter`, `dragover`, `drop`, `dragend` với cùng một đối tượng `DataTransfer`, giống như khi người dùng kéo thả thật. Em truyền hai phần tử vào JavaScript bằng `arguments[0]` và `arguments[1]`. Em kéo A sang B rồi kéo ngược lại để kiểm tra hai cột trở về như ban đầu, như vậy chắc chắn việc kéo-thả thực sự có tác dụng chứ không phải trùng hợp.

Qua bài này em hiểu `ActionChains` là cách giả lập thao tác chuột của người dùng, còn `execute_script` thì can thiệp thẳng vào trang bằng JavaScript. Cách đầu sát với người dùng thật hơn, còn cách sau thì chắc chắn hơn. Kết quả là 2/2 test đạt.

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
