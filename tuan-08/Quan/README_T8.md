# T8 - Cuộn trang & chụp màn hình

## Mục tiêu
Kiểm thử cuộn vô hạn và menu nổi trên https://the-internet.herokuapp.com, có chụp màn hình.

## Các file
| File | Nội dung |
|---|---|
| `test_t8_infinite_scroll.py` | `/infinite_scroll`: cuộn 3 lần, kiểm tra số đoạn văn tăng |
| `test_t8_floating_menu.py` | `/floating_menu`: cuộn xuống đáy, kiểm tra menu và 4 liên kết |
| `conftest.py` | Fixture `driver` và hook chụp màn hình khi test lỗi |

## Cài đặt và chạy
Cần Python 3 và Chrome. Ba file trên phải nằm cùng thư mục.

```
pip install selenium pytest
pytest -v -s test_t8_infinite_scroll.py test_t8_floating_menu.py
```

## Hàm chính
- `execute_script`: cuộn trang, lấy toạ độ phần tử.
- `find_elements`: đếm số đoạn văn.
- `is_displayed()`, `current_url`: kiểm tra hiển thị và địa chỉ trang.
- `save_screenshot()`: chụp cửa sổ. `element.screenshot()`: chụp một phần tử.
- `pytest_runtest_makereport`: hook chụp ảnh khi test lỗi.

## Kết quả mong đợi
Hai test `PASSED`, ảnh nằm trong thư mục `screenshots`.
