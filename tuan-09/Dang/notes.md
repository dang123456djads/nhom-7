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

Tuần này em làm hai trang có điểm chung là phần tử không phải lúc nào cũng có mặt. Ở trang Entry Ad, hộp quảng cáo không hiện ngay khi mở trang mà hiện sau một khoảng thời gian không cố định. Nếu dùng `time.sleep` thì em không biết nên chờ bao lâu: chờ ít thì test lỗi, chờ nhiều thì test chậm. Vì vậy em dùng `WebDriverWait` với `EC.visibility_of_element_located` để chờ đúng đến lúc quảng cáo hiện ra, và khi bấm Close thì dùng `EC.invisibility_of_element_located` để chắc chắn hộp đã ẩn hẳn rồi mới kiểm tra tiếp.

Trong lúc làm, em gặp một lỗi do em hiểu sai cách trang hoạt động. Em nghĩ rằng đóng quảng cáo rồi tải lại trang thì quảng cáo sẽ không hiện nữa, nên viết test chờ quảng cáo và mong bị `TimeoutException`. Khi chạy thật thì quảng cáo vẫn hiện lại, test bị FAIL và hook trong `conftest.py` đã tự chụp lại màn hình lúc lỗi. Từ đó em rút ra là phải chạy thử để xem trang thật sự hoạt động ra sao chứ không nên đoán. Em sửa lại thành hai test: một test kiểm tra link "click here" làm quảng cáo hiện lại sau khi tải trang, và một test dùng `pytest.raises(TimeoutException)` để chứng minh quảng cáo đã đóng thì không tự hiện ra nữa khi chưa tải lại trang. Sau khi sửa, em chạy file này 3 lần liên tiếp đều đạt.

Ở trang Disappearing Elements, link "Gallery" lúc có lúc không sau mỗi lần tải lại. Em nhận ra nếu dùng `find_element` thì khi không có link sẽ bị `NoSuchElementException`, nên em dùng `find_elements` vì hàm này trả về danh sách rỗng, rồi dùng `len()` để đếm. Em tải lại trang 10 lần, một lần chạy thì Gallery xuất hiện 6/10 lần, còn 4 link Home, About, Contact Us, Portfolio thì lần nào cũng tìm được bằng `By.LINK_TEXT`. Kết quả cuối cùng là 5/5 test đạt.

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
