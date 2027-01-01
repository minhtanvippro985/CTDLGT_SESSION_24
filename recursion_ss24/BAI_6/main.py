"""Chương trình menu dòng lệnh theo dõi điện tiêu thụ EVN. Chạy: python main.py"""
from dien_nang import (
    make_usage,
    check_int,
    build_prefix,
    usage_between,
    compare_previous,
    peak_period,
    periods_over,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN - ĐIỆN TIÊU THỤ THEO NGÀY =====")
    print("1. Xem chỉ số từng ngày")
    print("2. Tổng điện trong khoảng ngày")
    print("3. So với kỳ liền trước")
    print("4. Kỳ dùng nhiều điện nhất")
    print("5. Các kỳ vượt ngưỡng")
    print("6. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_int(input("Từ ngày: "), 1, days, "Ngày")
    return first, check_int(input("Đến ngày: "), 1, days, "Ngày")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần."""
    usage = make_usage()
    prefix = build_prefix(usage)
    days = len(usage)

    while True:
        show_menu()
        try:
            choice = check_int(input("Chọn chức năng (1-6): "), 1, 6, "Chức năng")
        except ValueError as err:
            print("Lỗi: %s" % err)
            continue

        if choice == 1:
            for day, kwh in enumerate(usage, start=1):
                print("Ngày %d: %d kWh" % (day, kwh))
            print("Có %d ngày, tổng %d kWh" % (days, prefix[days]))

        elif choice == 2:
            try:
                first, last = ask_range(days)
                total = usage_between(prefix, first, last)
            except ValueError as err:
                print("Lỗi: %s" % err)
                continue
            print("Ngày %d đến %d: %d kWh" % (first, last, total))

        elif choice == 3:
            try:
                first, last = ask_range(days)
                curr_kwh, prev_kwh, diff = compare_previous(prefix, first, last)
            except ValueError as err:
                print("Lỗi: %s" % err)
                continue
            if prev_kwh is None:
                print("Ngày %d đến %d: %d kWh, chưa đủ dữ liệu kỳ trước" % (first, last, curr_kwh))
            else:
                print(
                    "Ngày %d đến %d: %d kWh, kỳ trước %d kWh, chênh %+d kWh"
                    % (first, last, curr_kwh, prev_kwh, diff)
                )

        elif choice == 4:
            try:
                k = check_int(input("Số ngày: "), 1, days, "Số ngày")
            except ValueError as err:
                print("Lỗi: %s" % err)
                continue
            peak = peak_period(prefix, k)
            if peak is None:
                print("Lỗi: Số ngày phải là số nguyên từ 1 đến %d" % days)
                continue
            start_day, total = peak
            end_day = start_day + k - 1
            print("Kỳ %d ngày dùng nhiều nhất: ngày %d đến %d, %d kWh" % (k, start_day, end_day, total))

        elif choice == 5:
            try:
                k = check_int(input("Số ngày: "), 1, days, "Số ngày")
                limit = check_int(input("Ngưỡng: "), 0, 1000000, "Ngưỡng")
            except ValueError as err:
                print("Lỗi: %s" % err)
                continue
            starts = periods_over(prefix, k, limit)
            if not starts:
                print("Không có kỳ %d ngày nào vượt %d kWh" % (k, limit))
            else:
                starts_text = ", ".join(str(day) for day in starts)
                print("Có %d kỳ %d ngày vượt %d kWh, bắt đầu từ ngày: %s" % (len(starts), k, limit, starts_text))

        elif choice == 6:
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
