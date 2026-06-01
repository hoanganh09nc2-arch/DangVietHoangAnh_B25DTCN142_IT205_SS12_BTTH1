cart_items = [
    {"id": "P001", "name": "Dien thoai iPhone 15", "number": 1, "price": 25000000},
    {"id": "P002", "name": "Op lung Silicon", "number": 2, "price": 150000}
]

while True:
    choice = int(input(f"""
===============================================
            SHOPEE CART MANAGE SYSTEM
===============================================
1. Xem chi tiết giỏ hàng  & Tính tổng tiền   
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của 1 sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
=============================================== 
Mời bạn nhập chức năng (1-5):
"""))

    match choice:
        case 5:
            print("Thoát chương trình !!")
            break

        case 1:
            qty = 0
            total_cost = 0
            print("""
--- CHI TIẾT GIỎ HÀNG ---
STT | Mã SP | Tên Sản Phẩm             | SL | Đơn Giá        | Thành tiền
-------------------------------------------------------------------------------""")
            for i, item in enumerate(cart_items, start=1):
                qty += item["number"]
                cost = item["price"] * item["number"]
                total_cost += cost
                print(f"{i:<4}| {item['id']:<6}| {item['name']:<25}| {item['number']:<3}| {item['price']:<15,}đ| {cost:,}đ")
            print(f"""
-------------------------------------------------------------------------------
=> Tổng số lượng sản phẩm trong giỏ: {qty}
=> TỔNG TIỀN THANH TOÁN: {total_cost:,}đ""")

        case 2:
            print("\nThêm sản phẩm:")
            id_new   = input("Mã sản phẩm: ").strip().upper()   
            name_new = input("Tên sản phẩm: ").strip()
            number_new = int(input("Số lượng: "))
            price_new  = float(input("Đơn giá: "))

            flag = False
            for item in cart_items:
                if id_new == item["id"]:
                    item["number"] += number_new   
                    print(f"Sản phẩm đã có trong giỏ hàng. Cộng dồn số lượng: {item['number']}")
                    flag = True
                    break

            if flag == False:                          
                new_item = {
                    "id": id_new,
                    "name": name_new,
                    "number": number_new,
                    "price": price_new
                }
                cart_items.append(new_item)
                print("Thêm sản phẩm mới thành công!")
        
        case 3:
            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            flag = 0 
            for i in cart_items:
                if update_id == i["id"]:
                    number_up = int(input("Nhập số lượng mới cần thay đổi: "))
                    i["number"] = number_up
                    print("Cập nhật số lượng thành công")
                    break
                else:
                    print("Không tìm thấy sản phẩm")
                    break
        
        case 4:
            delete_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
            flag = 0 
            for i in cart_items:
                if delete_id == i["id"]:
                    cart_items.remove(i)
                    print("Xóa sản phẩm thành công")
                    break
                else:
                    print("Không tìm thấy sản phẩm")
                    break


