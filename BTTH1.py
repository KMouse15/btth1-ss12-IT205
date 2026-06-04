cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("""
=============================================
        SHOPEE CART MANAGEMENT SYSTEM
=============================================
1. Xem chi tiết giỏ hàng & tính tổng tiền
2. Thêm sản phẩm mới / cộng dồn số lượng
3. Cập nhật số lượng của một gói sản phẩm   
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình !
=============================================
""")
    
    choice = int(input("Nhập lựa chọn của bạn: "))
    match choice:
        case 1:
            print("---CHI TIẾT GIỎ HÀNG---")
            print(f'{"STT":<3} | {"Mã SP":<5} | {"Tên Sản Phẩm":<20} | {"SL":<3} | {"Đơn Giá":<10} | {"Thành Tiền":<15}')
            total_money = 0; total_product = 0; money_product = 0;
            for index, value in enumerate(cart_items, start=1):
                money_product += value.get('number') * value.get('price')
                print(f'{index:<3} | {value.get("id"):<5} | {value.get("name"):<20} | {value.get("number"):<3} | {value.get("price"):<10} | {value.get("number") * value.get("price"):<15}')
                total_product += value.get('number')
                total_money += money_product
            print("=> Tổng số lượng sản phẩm trong giỏ: ",total_product)
            print("=> TỔNG TIỀN THANH TOÁN: ",total_money)
        case 2:
            pro_id = input("Nhập mã sản phẩm: ")
            pro_name = input("Nhập tên sản phẩm: ")

            while True:
                pro_number = input("Nhập số lượng sản phẩm: ")
                if pro_number.isdigit():
                    pro_number = int(pro_number)
                    break
                print("Nhập không hợp lệ!")

            while True:
                pro_price = input("Nhập đơn giá: ")
                if pro_price.isdigit():
                    pro_price = int(pro_price)
                    break
                print("Nhập không hợp lệ!")

            found = False

            for item in cart_items:
                if item["id"] == pro_id:
                    item["number"] += pro_number
                    found = True
                    print("ID đã tồn tại, tiến hành cộng dồn số lượng...")
                    break

            if not found:
                new_pro = {
                    "id": pro_id,
                    "name": pro_name,
                    "number": pro_number,
                    "price": pro_price
                }

                cart_items.append(new_pro)
                print("ID không tồn tại, tiến hành thêm mới...")
        case 3:
            pro_id = input("Nhập mã sản phẩm cần cập nhật: ")

            while True:
                new_number = input("Nhập số lượng mới: ")
                if new_number.isdigit():
                    new_number = int(new_number)
                    break
                else:
                    print("Nhập không hợp lệ!")

            found = False

            for item in cart_items:
                if item["id"] == pro_id:
                    item["number"] = new_number
                    found = True
                    print("Cập nhật thành công!")
                    break

            if found == False:
                print("Không tìm thấy sản phẩm!")
        case 4:
            pro_id = input("Nhập mã sản phẩm cần xóa: ")

            found = False

            for item in cart_items:
                if item["id"] == pro_id:
                    cart_items.remove(item)
                    found = True
                    print("Xóa sản phẩm thành công!")
                    break

            if found == False:
                print("Không tìm thấy sản phẩm!")
        case 5:
            print("Thoát chương trình !")
            break
        case _:
            print("Lựa chọn không hợp lệ !")

    