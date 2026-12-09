# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Thêm giá | Giá (chuỗi, đổi sang số nguyên) | `Đã thêm phiên 11.` | Không phải số nguyên hoặc ngoài 1.000–10.000.000: `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| 2. Xem k phiên | k (chuỗi, đổi sang số nguyên) | Các giá gần nhất và `Trung bình 3 phiên: 102.733đ` | k không phải số nguyên dương: `Lỗi: Số phiên phải là số nguyên dương`; k lớn hơn số phiên thì lấy tất cả |
| 3. Mua bán tốt nhất | Không nhập | `Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu.` | Giá giảm dần, rỗng, một phiên: `Không có cách mua bán nào có lãi.`; cùng lãi: bán sớm nhất rồi mua sớm nhất |
| 4. Đo hiệu năng | Không nhập | Bảng n, thời gian (ms), getsizeof (byte) | Không có |
| 5. Thoát | Không nhập | `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` | Không có |
| Menu | Lựa chọn (chuỗi) | Chạy chức năng rồi in lại menu | Khác 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo list giá từ `make_prices()`.
2. Lặp: in menu, đọc lựa chọn, gọi hàm nghiệp vụ tương ứng, in kết quả.
3. Gặp `ValueError` thì in `Lỗi: <thông báo>` rồi quay về menu; chọn 5 thì thoát.

Mã giả `best_trade`:

```
duyệt từng phiên theo thứ tự:
    lãi = giá - giá_thấp_nhất_trước_đó
    nếu lãi > 0 và lãi > lãi_tốt_nhất: ghi nhận (phiên mua, phiên này, lãi)
    nếu giá < giá_thấp_nhất: cập nhật giá thấp nhất và phiên của nó
```

Giá thấp nhất chỉ lấy từ các phiên trước nên bán luôn sau mua. So sánh chặt nên cùng lãi thì giữ phiên bán sớm nhất, cùng giá thấp thì giữ phiên mua sớm nhất.

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n-1)/2, khoảng 1,25 × 10^11 | O(n²) | Hơn 1 giờ (chạy không xong) |
| Một lượt | Khoảng 2n, tức 10^6 | O(n) | Khoảng 25 ms |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | 1 | chưa có |
| 2 | 98.200 | 1 | 700 |
| 3 | 96.800 | 3 | 700 |
| 4 | 95.400 | 4 | 700 |
| 5 | 99.100 | 4 | 3.700 |
| 6 | 101.300 | 4 | 5.900 |
| 7 | 100.200 | 4 | 5.900 |
| 8 | 102.800 | 4 | 7.400 |
| 9 | 101.900 | 4 | 7.400 |
| 10 | 103.500 | 4 | 8.100 |

Kết quả: mua phiên 4, bán phiên 10, lãi 8.100đ.

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.12.3, Linux.

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 2,55 | 444.376 |
| 100.000 | 5,37 (x2,1) | 800.984 |
| 200.000 | 10,27 (x1,9) | 1.624.056 |

- Khi n gấp đôi, thời gian tăng khoảng 2 lần (O(n)); getsizeof cũng tăng khoảng 2 lần vì mỗi phần tử chiếm khoảng 8 byte.
- `getsizeof` của list không tính bộ nhớ của các số bên trong; nó chỉ tính chính list (mảng con trỏ), còn mỗi số nguyên là một đối tượng riêng.