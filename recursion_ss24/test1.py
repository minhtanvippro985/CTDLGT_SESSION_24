# Bài 1. Tìm hai ngày có lượng khách đạt chỉ tiêu
# Một quán cà phê thống kê số lượng khách trong 7 ngày:
# so_khach = [35, 42, 28, 50, 30, 45, 25]
# Chủ quán muốn tìm hai ngày có tổng số khách bằng 70 người để phục vụ việc phân tích doanh thu.
# Yêu cầu:
# Viết hàm tìm tất cả các cặp ngày có tổng số khách bằng 70.
# Sử dụng hai vòng lặp lồng nhau.
# Không được ghép một ngày với chính nó.
# Không in trùng một cặp ngày.
# Hiển thị số thứ tự của hai ngày và lượng khách tương ứng.


so_khach = [35, 42, 28, 50, 30, 45, 25]

def find_pairs(array_list , total):
    result = []
    for i in range(len(array_list)):
        for j in range(i + 1 , len(array_list)):
            if array_list[i] + array_list[j] == total:
                result.append((i , j))
    return result


print(find_pairs(so_khach , 70))