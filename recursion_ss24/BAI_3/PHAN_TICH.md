# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|----|----|----|----|
| Xem số chuyến | Chọn `1`; không cần nhập thêm | Số chuyến từng giờ và `Có 24 giờ` | Không có dữ liệu khung cần kiểm tra |
| Đông nhất | Chọn `2`, nhập `k` (số nguyên) | Khung `k` giờ có tổng chuyến lớn nhất | `k` không từ 1 đến 24: báo lỗi; nếu bằng nhau chọn khung sớm nhất |
| Vắng nhất | Chọn `3`, nhập `k` (số nguyên) | Khung `k` giờ có tổng chuyến nhỏ nhất | `k` không từ 1 đến 24: báo lỗi; nếu bằng nhau chọn khung sớm nhất |
| Trung bình trượt | Chọn `4`, nhập `k` (số nguyên) | Trung bình chuyến của từng khung, làm tròn 1 chữ số thập phân | `k` không từ 1 đến 24: báo lỗi |
| Thoát | Chọn `5` | `Tạm biệt!` | — |
| Lựa chọn menu | Chọn ngoài `1`–`5` | — | Báo lựa chọn không hợp lệ, in lại menu |

Các hàm nghiệp vụ nhận danh sách chuyến và `k`, không đọc/ghi màn hình; `k` không hợp lệ hoặc không có khung thì trả kết quả rỗng (`None` với `busiest`/`quietest`). Dữ liệu đầu vào không bị thay đổi.

## 2. Luồng chương trình

Tạo danh sách chuyến → lặp và in menu → đọc lựa chọn. Chọn `1` thì in dữ liệu; chọn `2`–`4` thì đọc, kiểm tra `k`, gọi hàm tương ứng và in kết quả; chọn `5` thì chào tạm biệt và dừng. Lựa chọn hoặc `k` sai thì báo lỗi, rồi tiếp tục vòng lặp.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

1. Nếu `k` không phải số nguyên trong `[1, n]`, trả danh sách rỗng.
2. Cộng `k` phần tử đầu để có tổng cửa sổ đầu tiên.
3. Với mỗi giờ kế tiếp: cộng chuyến giờ mới, trừ chuyến giờ rời cửa sổ; lưu tổng mới.
4. Trả danh sách tổng các cửa sổ. Lưu đồ: **Bắt đầu → kiểm tra k → khởi tạo tổng đầu → trượt/cập nhật/lưu tổng đến hết dữ liệu → trả kết quả → Kết thúc**.

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|----|----|----|----|
| 0h-2h | 0h: 40, 1h: 25, 2h: 15 | — | 80 |
| 1h-3h | 3h: 10 | 0h: 40 | 50 |
| 2h-4h | 4h: 20 | 1h: 25 | 45 |
| 3h-5h | 5h: 60 | 2h: 15 | 90 |
| 4h-6h | 6h: 180 | 3h: 10 | 260 |

## 4. Số khung; dấu so sánh trong busiest

Với `n` giờ và `1 ≤ k ≤ n`, số khung là `n - k + 1`; nếu `k > n` thì không đủ giờ liên tiếp để tạo một khung nên số khung bằng 0. Trong `busiest` dùng `>` (không dùng `>=`): chỉ cập nhật khi tổng lớn hơn, vì vậy trường hợp bằng nhau giữ vị trí trước. Ví dụ `k = 1`, giờ 8 và 18 đều có 510 chuyến, kết quả là giờ 8.

## 5. Số phép cộng và Big-O

Với `n = 300.000`, `k = 100.000`, có `200.001` khung. Cách cũ cộng lại từng khung cần khoảng `200.001 × 100.000 = 20.000.100.000` phép cộng phần tử, độ phức tạp `O((n-k+1)k)` (xấp xỉ `O(nk)`). Cửa sổ trượt cộng `99.999` lần để tạo tổng đầu, rồi chỉ cần `200.000` phép cộng và `200.000` phép trừ để cập nhật các khung sau: tổng số phép cộng là `299.999`, độ phức tạp `O(n)`. Cả hai lưu danh sách kết quả nên cần `O(n-k+1)` bộ nhớ.