# Một khách hàng có ngân sách 500 nghìn đồng để mua hai sản phẩm.
# Danh sách giá sản phẩm đã được sắp xếp tăng dần:
# gia_san_pham = [50, 100, 150, 200, 250, 300, 350, 400]
# Yêu cầu:
# 1.     Viết hàm tim_san_pham(gia_san_pham, ngan_sach).
# 2.     Sử dụng hai biến low và high.
# 3.     Nếu tổng hai giá nhỏ hơn ngân sách, tăng low.
# 4.     Nếu tổng hai giá lớn hơn ngân sách, giảm high.
# 5.     Tìm và in tất cả các cặp sản phẩm có tổng giá bằng ngân sách.
# 6.     Không sử dụng hai vòng lặp lồng nhau.


gia_san_pham = [50, 100, 150, 200, 250, 300, 350, 400]

def find_pairs_bin(array_list , budget):
    low = 0
    hight = len(array_list) - 1
    result = []

    while low < hight:
        sum = array_list[low] + array_list[hight]
        if sum == budget:
            result.append((array_list[low] , array_list[hight]))
            low += 1 
            hight -= 1
        elif sum < budget:
            low += 1
        else:
            hight -= 1
    return result

print(find_pairs_bin(gia_san_pham , 500))