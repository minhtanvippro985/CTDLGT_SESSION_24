# Phân tích và thiết kế: điện tiêu thụ theo ngày EVN

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem ngày | `1` | Mỗi ngày; tổng số ngày và kWh | — |
| Tổng khoảng | `2`, ngày đầu `a`, ngày cuối `b` | Tổng kWh từ `a` đến `b`, gồm cả hai ngày | Sai ngày: báo lỗi ngày; `a > b`: khoảng ngày không hợp lệ |
| So kỳ trước | `3`, `a`, `b` | Tổng kỳ này, kỳ trước cùng độ dài và chênh lệch có dấu | Không đủ ngày trước đó: báo chưa đủ dữ liệu; bằng nhau in `+0` |
| Kỳ cao nhất | `4`, số ngày `k` | Ngày bắt đầu/kết thúc và tổng kWh lớn nhất | `k` không hợp lệ: báo lỗi; hòa chọn kỳ sớm nhất |
| Vượt ngưỡng | `5`, `k`, ngưỡng nguyên | Số kỳ và ngày bắt đầu có tổng **lớn hơn** ngưỡng | Bằng ngưỡng không tính là vượt; không có kỳ thì báo không có |
| Thoát | `6` | `Tạm biệt!` | — |

## 2. Luồng chương trình

Tạo dữ liệu và mảng cộng dồn một lần → lặp menu → đọc, kiểm tra lựa chọn → hỏi tham số tương ứng → gọi hàm nghiệp vụ và in kết quả. Nếu đầu vào sai, in lỗi rồi tiếp tục; chọn `6` thì kết thúc.

## 3. Mảng cộng dồn; công thức một kỳ và kỳ liền trước; chạy tay

`P[0]=0`, `P[i]` là tổng kWh từ ngày 1 đến `i`. Với `[a,b]`: `P[b] - P[a-1]`.

| Ngày `i` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Điện (kWh) | 8 | 7 | 9 | 12 | 15 | 14 | 9 | 8 | 8 | 11 | 18 | 21 | 19 | 10 | 9 | 7 | 8 | 16 | 20 | 17 |
| `P[i]` | 8 | 15 | 24 | 36 | 51 | 65 | 74 | 82 | 90 | 101 | 119 | 140 | 159 | 169 | 178 | 185 | 193 | 209 | 229 | 246 |

Kỳ trước dài `L=b-a+1`: ngày `a-L` đến `a-1`; tổng `P[a-1]-P[a-L-1]`. Chỉ đủ dữ liệu khi `a-L ≥ 1`.

| Kỳ hiện tại | Tổng kỳ hiện tại | Kỳ trước / tổng | Kết quả |
|---|---:|---|---|
| Ngày 4–6 | `P[6]-P[3]=41` | Ngày 1–3: `P[3]-P[0]=24` | Chênh `+17` |
| Ngày 3–5 | `P[5]-P[2]=36` | Cần ngày 0, không đủ | Chưa đủ dữ liệu |
| Ngày 11–13 | `P[13]-P[10]=58` | Ngày 8–10: `P[10]-P[7]=27` | Chênh `+31` |

## 4. Kỳ k ngày: hai ô, phạm vi của ngày bắt đầu, số kỳ

Kỳ bắt đầu ngày `s` dùng hai ô `P[s+k-1]` và `P[s-1]`, tổng là hiệu của chúng. `s` chạy từ `1` đến `n-k+1`, nên có `n-k+1` kỳ nếu `1≤k≤n`; `k>n` thì không có kỳ nào. Với kỳ cao nhất, chỉ thay kết quả khi tổng mới lớn hơn (`>`), giữ kỳ sớm nhất khi hòa. `periods_over` dùng `>` nên tổng bằng ngưỡng không vượt.

## 5. Cửa sổ trượt so với mảng cộng dồn; Big-O

| Cách tìm kỳ cao nhất | Tính tổng các kỳ | Thời gian | Bộ nhớ phụ |
|---|---|---|---|
| Cộng lại từng kỳ | Tối đa `k-1` phép cộng mỗi kỳ | `O((n-k+1)k)` | `O(1)` |
| Cửa sổ trượt | Khởi tạo `k-1` phép cộng; mỗi kỳ sau 1 cộng và 1 trừ | `O(n)` | `O(1)` |
| Mảng cộng dồn | Mỗi kỳ 2 lần đọc mảng, 1 phép trừ; dựng mảng tốn `n` phép cộng | `O(n)` để dựng và quét; truy vấn một kỳ `O(1)` | `O(n)` cho mảng |

Các hàm cũ cộng lại từng ngày: `usage_between`/`compare_previous` là `O(k)`, `peak_period`/`periods_over` là `O((n-k+1)k)`. Với mảng cộng dồn đã dựng một lần, hai truy vấn khoảng là `O(1)`; tìm kỳ cao nhất/vượt ngưỡng là `O(n)` do duyệt các ngày bắt đầu (ngoài bộ nhớ chứa kết quả).
