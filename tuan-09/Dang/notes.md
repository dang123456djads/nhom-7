# Tuần 9 – Đăng

Nhánh: `t09-Dang` · Chức năng (W3): **Quảng cáo bật lên & phần tử lúc có lúc không** – `/entry_ad`, `/disappearing_elements`

Tài liệu selenium-python đã dùng: 5.1 Explicit Waits · 7.1 Exceptions · 4.4 By Link Text

## Đã làm

### Bài 1 – `test_entry_ad.py` (3 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_quang_cao_hien_va_dong_duoc` | Mở trang, `WebDriverWait` + `EC.visibility_of_element_located` chờ hộp quảng cáo, bấm Close | Tiêu đề "THIS IS A MODAL WINDOW"; sau khi bấm thì `EC.invisibility_of_element_located` xác nhận hộp đã ẩn. Chụp ảnh lúc quảng cáo hiện |
| `test_bam_click_here_thi_quang_cao_hien_lai` | Đóng quảng cáo, bấm link "click here" (`#restart-ad`), `refresh()` | Quảng cáo hiện lại |
| `test_quang_cao_da_dong_thi_khong_hien_nua` | Đóng quảng cáo rồi chờ nó hiện trong 2 giây | Bị `TimeoutException`, bắt bằng `pytest.raises` |

### Bài 2 – `test_disappearing_elements.py` (2 test)
| Test | Thao tác | Kết quả mong đợi |
|---|---|---|
| `test_cac_link_co_dinh_luon_co` | `refresh()` 5 lần | Home, About, Contact Us, Portfolio lần nào cũng tìm được bằng `By.LINK_TEXT` |
| `test_link_gallery_luc_co_luc_khong` | `refresh()` 10 lần, đếm `len(find_elements(By.LINK_TEXT, "Gallery"))` | Mỗi lần có 0 hoặc 1 link Gallery; menu có 4 + số Gallery link. Chụp ảnh menu |

`conftest.py`: dùng lại fixture `driver` và hook tự chụp màn hình khi test lỗi từ tuần 8.

## Nhận xét
- Quảng cáo hiện sau một khoảng thời gian không cố định, nên phải dùng `WebDriverWait` thay vì `time.sleep`.
- `find_element` không tìm thấy sẽ ném `NoSuchElementException`. Với phần tử lúc có lúc không (Gallery), em dùng `find_elements` vì nó trả về danh sách rỗng, rồi `len()` để đếm, nên không bị lỗi.
- **Lỗi gặp phải:** lúc đầu em nghĩ đóng quảng cáo rồi tải lại trang thì quảng cáo không hiện nữa và viết test chờ `TimeoutException`. Chạy thật thì quảng cáo vẫn hiện lại, test FAIL và hook chụp được màn hình lỗi. Em sửa lại: kiểm tra link "click here" bật lại quảng cáo, và kiểm tra `TimeoutException` khi quảng cáo đang ẩn (không tải lại trang).
- Một lần chạy: Gallery xuất hiện 6/10 lần tải lại.
- Kết quả: **5/5 test PASS**, riêng `test_entry_ad.py` chạy 3 lần liên tiếp đều 3/3 PASS.

## Cách chạy
```bash
cd tuan-09/Dang
pytest -v -s
```

## Kết quả
Trong `tuan-09/Dang/anh/`:
- `ket_qua_pytest.txt`: kết quả chạy pytest (5 passed)
- `entry_ad_quang_cao_hien.png`: lúc quảng cáo hiện ra
- `disappearing_elements_menu.png`: menu sau 10 lần tải lại

## Phần có AI gợi ý (giải thích lại được)
- AI gợi ý dùng `find_elements` + `len()` cho phần tử lúc có lúc không, thay vì `find_element` + `try/except`.
- AI gợi ý dùng `pytest.raises(TimeoutException)` để kiểm tra phần tử *không* xuất hiện.
