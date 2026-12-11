# T7 - Hộp thoại JavaScript & chuột phải

## Mục tiêu
Tự động xử lý hộp thoại Alert, Confirm, Prompt và thao tác chuột phải trên https://the-internet.herokuapp.com.

## Các file
| File | Trang | Nội dung |
|---|---|---|
| `t7_javascript_alerts.py` | `/javascript_alerts` | Alert (OK), Confirm (OK, Cancel), Prompt (nhập chữ, Cancel) |
| `t7_context_menu.py` | `/context_menu` | Chuột phải vào khung `#hot-spot`, kiểm tra và đóng hộp thoại |

## Cài đặt và chạy
Cần Python 3 và Chrome.

```
pip install selenium
python t7_javascript_alerts.py
python t7_context_menu.py
```

## Hàm chính
- `EC.alert_is_present()`: chờ hộp thoại xuất hiện.
- `switch_to.alert`: chuyển sang hộp thoại.
- `text`, `accept()`, `dismiss()`, `send_keys()`: đọc nội dung, bấm OK, bấm Cancel, nhập chữ.
- `ActionChains(driver).context_click(element).perform()`: chuột phải.

## Kết quả mong đợi
Mỗi script in nội dung hộp thoại và kết thúc bằng dòng `PASS`.
