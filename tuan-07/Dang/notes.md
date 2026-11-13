# Tuần 7 – Đăng

Nhánh: `t07-Dang` · Chức năng (W3): **Hộp thoại JavaScript & chuột phải** – `/javascript_alerts`, `/context_menu`

Tài liệu selenium-python đã dùng: 3.5 Popup dialogs · 7.3 Alerts · 7.2 Action Chains · 5.1 Explicit Waits

## Đã làm

### Bài 1 – `test_javascript_alerts.py` (6 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_js_alert_accept` | Bấm *Click for JS Alert* → `accept()` | Hộp thoại "I am a JS Alert", dòng kết quả "You successfully clicked an alert" |
| `test_js_confirm_accept` | Bấm *Click for JS Confirm* → `accept()` | "You clicked: Ok" |
| `test_js_confirm_dismiss` | Bấm *Click for JS Confirm* → `dismiss()` | "You clicked: Cancel" |
| `test_js_prompt_nhap_chu` | Bấm *Click for JS Prompt* → `send_keys("Dang")` → `accept()` | "You entered: Dang" |
| `test_js_prompt_dismiss` | Bấm *Click for JS Prompt* → `dismiss()` | "You entered: null" |
| `test_khong_con_alert_sau_khi_dong` | Đóng alert rồi gọi lại `switch_to.alert` | Báo `NoAlertPresentException` |

### Bài 2 – `test_context_menu.py` (3 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_chuot_phai_hien_alert` | `ActionChains.context_click(hot_spot).perform()` | Alert "You selected a context menu", đóng xong không còn alert |
| `test_chuot_trai_khong_hien_alert` | Bấm chuột trái vào ô | Không có alert (`TimeoutException` sau 2 giây) |
| `test_chuot_phai_ngoai_o_khong_hien_alert` | Chuột phải vào tiêu đề, ngoài ô | Không có alert |

`conftest.py` chứa fixture `driver`: mở Chrome trước mỗi test và `quit()` sau test, nên mỗi test chạy độc lập.

## Nhận xét
- Hộp thoại JS (alert / confirm / prompt) **không phải phần tử HTML**, nên không tìm bằng `find_element` được mà phải chuyển vào bằng `driver.switch_to.alert`.
- Không nên chuyển vào alert ngay sau khi bấm nút vì hộp thoại có thể chưa kịp hiện. Em dùng **Explicit Wait** `WebDriverWait(driver, 5).until(EC.alert_is_present())`, điều kiện này vừa chờ vừa trả về luôn đối tượng alert.
- `accept()` tương đương bấm OK, `dismiss()` tương đương bấm Cancel. Với prompt, `send_keys()` gõ chữ vào ô nhập (trên Chrome chữ không hiện ra nhưng vẫn được gửi đi, kết quả "You entered: Dang" chứng minh điều đó). Bấm Cancel thì prompt trả về `null`.
- Chuột phải không có hàm sẵn trên WebElement, phải dùng **ActionChains**: các thao tác được xếp hàng rồi chỉ chạy khi gọi `perform()`.
- Ngoài trường hợp đúng, em viết thêm các test **phủ định** (chuột trái, chuột phải ngoài ô, gọi alert khi đã đóng). Các test này dùng `pytest.raises` để kiểm tra đúng loại ngoại lệ (`TimeoutException`, `NoAlertPresentException`).
- Kết quả: **9/9 test PASS**.

## Cách chạy
```bash
cd tuan-07/Dang
pytest -v -s
```
Chạy không hiện cửa sổ trình duyệt (PowerShell): `$env:HEADLESS="1"; pytest -v -s`

## Kết quả
Ảnh trong `tuan-07/Dang/anh/`:
- `KQ_test_javascript_alerts.png`: 6 passed
- `KQ_test_context_menu.png`: 3 passed

## Phần có AI gợi ý (giải thích lại được)
- AI gợi ý dùng `EC.alert_is_present()` thay cho `time.sleep()`: chờ tối đa 5 giây nhưng có alert là chạy tiếp ngay, nên nhanh và ổn định hơn.
- AI gợi ý cách kiểm tra "không có alert" bằng `pytest.raises(TimeoutException)` với thời gian chờ ngắn (2 giây).
- AI gợi ý tách fixture `driver` sang `conftest.py` để pytest tự dùng cho mọi file test trong thư mục.
