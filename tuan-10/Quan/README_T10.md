# T10 - Kéo-thả HTML5 (Drag and Drop)

## Mục tiêu
Kéo-thả hai cột A và B trên https://the-internet.herokuapp.com/drag_and_drop và kiểm tra chúng đổi chỗ.

## File
`t10_drag_and_drop.py`

## Cài đặt và chạy
Cần Python 3 và Chrome.

```
pip install selenium
python t10_drag_and_drop.py
```

## Cách làm
1. Kéo A sang B bằng `ActionChains.drag_and_drop().perform()`.
2. Nếu hai cột không đổi chỗ, dùng `execute_script` giả lập sự kiện kéo-thả HTML5.
3. Kéo thêm một lần bằng `execute_script` để đưa hai cột về như cũ.

## Hàm chính
`ActionChains`, `drag_and_drop`, `perform`, `execute_script`, `find_element(By.ID, ...)`, `text`.

## Kết quả mong đợi
Script in thứ tự hai cột và kết thúc bằng `T10: PASS`.
