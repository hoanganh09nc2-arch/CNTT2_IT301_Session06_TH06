"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError: 
            choice = "5"

        if choice == "1":
            try:
                count = add_price(prices, input("Giá đóng cửa (đồng): "))
                print(f"Đã thêm phiên {count}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            text = input("Số phiên: ").strip()
            if not (text.isascii() and text.isdigit()) or int(text) <= 0:
                print("Lỗi: Số phiên phải là số nguyên dương")
            else:
                recent, average = recent_average(prices, int(text))
                if not recent:
                    print("Chưa có phiên nào.")
                else:
                    print(", ".join(money(price) for price in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(average)}")
        elif choice == "3":
            result = best_trade(prices)
            if result is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy, sell, profit = result
                print(f"Mua phiên {buy}, bán phiên {sell}: lãi {money(profit)} mỗi cổ phiếu.")
        elif choice == "4":
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            previous_ms = None
            for n, ms, size in benchmark(SIZES):
                ratio = f" (x{ms / previous_ms:.1f})" if previous_ms else ""
                print(f"{n} | {ms:.2f}{ratio} | {size}")
                previous_ms = ms
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()