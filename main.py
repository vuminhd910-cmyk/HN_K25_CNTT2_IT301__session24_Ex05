"""Chương trình menu dòng lệnh ghép phụ kiện theo ngân sách FPT Shop. Chạy: python main.py"""
from ghep_phu_kien import make_catalog, money, check_amount, exact_pair, closest_pair, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")
    print("1. Xem danh mục")
    print("2. Ghép vừa đúng ngân sách")
    print("3. Ghép sát ngân sách nhất")
    print("4. Thêm phụ kiện")
    print("5. Thoát")


def label(pair):
    """Có sẵn. "FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ)"."""
    return " + ".join("%s %s (%s)" % (code, name, money(price)) for price, code, name in pair)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {row[1] for row in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for idx, (price, code, name) in enumerate(catalog, start=1):
                print(f"{idx}. {code} | {name} | {money(price)}")
            print(f"Có {len(catalog)} phụ kiện")

        elif choice == "2":
            raw_budget = input("Ngân sách: ")
            try:
                budget = check_amount(raw_budget)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            pair, steps = exact_pair(catalog, budget)
            if pair is not None:
                print(f"{money(budget)}: {label(pair)}, {steps} bước")
            else:
                print(f"{money(budget)}: không có hai món nào vừa đúng, {steps} bước")

        elif choice == "3":
            raw_budget = input("Ngân sách: ")
            try:
                budget = check_amount(raw_budget)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            pair = closest_pair(catalog, budget)
            if pair is not None:
                remainder = budget - (pair[0][0] + pair[1][0])
                print(f"{money(budget)}: {label(pair)}, còn dư {money(remainder)}")
            else:
                print(f"{money(budget)}: không đủ mua hai món")

        elif choice == "4":
            price_text = input("Giá: ")
            code = input("Mã: ")
            name = input("Tên: ")
            try:
                item, pos = add_item(catalog, codes, price_text, code, name)
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            print(f"Đã thêm {item[1]} ở vị trí {pos + 1}")

        elif choice == "5":
            print(f"Danh mục có {len(catalog)} phụ kiện. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main() 