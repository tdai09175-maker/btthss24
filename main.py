class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def show_menu(menu_list):
    if len(menu_list) == 0:
        print("Thực đơn hiện đang trống!")
        return

    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print("Mã món | Tên món | Giá bán | Trạng thái")
    print("-" * 50)

    for i in range(len(menu_list)):
        status = "Đang bán" if menu_list[i].is_available else "Ngừng bán"

        print(
            f"{menu_list[i].code:<6} | "
            f"{menu_list[i].name:<20} | "
            f"{menu_list[i].price:<8} | "
            f"{status}"
        )


def add_drink(menu_list):
    code = input("Nhập mã món: ").strip().upper()

    for i in range(len(menu_list)):
        if code == menu_list[i].code:
            print("Mã món đã tồn tại trong hệ thống!")
            return

    name = input("Nhập tên món: ").strip().title()

    try:
        price = float(input("Nhập giá bán: "))

        if price <= 0:
            print("Giá bán không hợp lệ!")
            return

    except ValueError:
        print("Giá bán phải là số!")
        return

    new_drink = Drink(code, name, price)

    menu_list.append(new_drink)

    print(f"Thành công: Đã thêm món {name} vào thực đơn!")


def update_status(menu_list):
    code = input("Nhập mã món cần cập nhật: ").strip().upper()

    for i in range(len(menu_list)):
        if code == menu_list[i].code:

            menu_list[i].toggle_available()

            status = (
                "Đang bán"
                if menu_list[i].is_available
                else "Ngừng bán"
            )

            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {status}")
            return

    print("Không tìm thấy món có mã này!")


while True:
    print("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
""")

    choice = input("Chọn chức năng (1-4): ").strip()

    match choice:
        case "1":
            show_menu(menu)

        case "2":
            add_drink(menu)

        case "3":
            update_status(menu)

        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")