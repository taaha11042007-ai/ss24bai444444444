from drink import Drink


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def find_drink(code):

    for drink in menu:

        if drink.code == code:
            return drink

    return None



def show_menu():

    print("\n--- DANH SÁCH ĐỒ UỐNG ---")

    print("Mã món | Tên món | Giá bán | Trạng thái")

    print("-----------------------------------------")

    for drink in menu:

        print(
            f"{drink.code} | "
            f"{drink.name} | "
            f"{drink.price} | "
            f"{drink.get_status()}"
        )



def add_drink():

    print("\n--- THÊM ĐỒ UỐNG MỚI ---")

    code = input("Nhập mã món: ")

    if find_drink(code):

        print("Mã món đã tồn tại trong hệ thống!")
        return


    name = input("Nhập tên món: ")


    try:

        price = int(
            input("Nhập giá bán: ")
        )


        if price <= 0:

            print("Giá bán không hợp lệ!")
            return


        new_drink = Drink(
            code,
            name,
            price
        )

        menu.append(new_drink)


        print(
            f"Thành công: Đã thêm món {name} vào thực đơn!"
        )


    except ValueError:

        print("Giá bán không hợp lệ!")



def update_status():

    print("\n--- CẬP NHẬT TRẠNG THÁI ---")

    code = input(
        "Nhập mã món cần cập nhật: "
    )


    drink = find_drink(code)


    if drink is None:

        print("Không tìm thấy món có mã này!")
        return


    drink.toggle_available()


    print(
        f"Đã cập nhật trạng thái món {code}."
    )

    print(
        f"Trạng thái hiện tại: {drink.get_status()}"
    )



def main():

    while True:

        print(
"""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
"""
        )


        try:

            choice = int(
                input("Chọn chức năng (1-4): ")
            )


            if choice == 1:

                show_menu()


            elif choice == 2:

                add_drink()


            elif choice == 3:

                update_status()


            elif choice == 4:

                print(
                    "Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!"
                )

                break


            else:

                print(
                    "Vui lòng chọn từ 1 đến 4!"
                )


        except ValueError:

            print(
                "Vui lòng nhập số!"
            )



if __name__ == "__main__":
    main()