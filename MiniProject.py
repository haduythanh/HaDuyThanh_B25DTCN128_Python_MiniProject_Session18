orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

def display_menu(orders_list):
    if orders_list:
        print("--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---")
        print("-"*72)
        print(f"| {"Mã Đơn":<10} | {"Tên Đại Lý":<20} | {"Giá Trị (VND)":<20} | {"Trạng Thái":<15}")
        for item in orders_list:
            print(f"| {item['id']:<10} | {item['name']:<20} | {item['price']:<20} | {item['status']:<15}")
        print("-"*72)
    else:
        print("Hiện chưa có đơn nào ở hệ thống !!")

def add_oders(orders_list):
    while True:
        new_oders = input("Nhập mã đơn sản phẩm mới: ").strip().upper()
        flag = False

        for item in orders_list:
                if item['id'] == new_oders:
                    print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
                    flag = True
                    break
        if not flag:
            break
            
    new_name = input("Nhập tên đại lý: ").strip().title()
    while True:
        new_price = int(input("Nhập giá của sản phẩm (VND): "))
        flag = 0

        if new_price < 0: 
            print("Giá không được nhỏ hơn 0!")
            flag = 1
        else:
            break

    new_orders = {
        'id' : new_oders,
        'name' : new_name,
        'price' : new_price,
        'status' : 'Unpaid'

    }
    orders_list.append(new_orders)
    print(f"[Thành công]: Đơn hàng {new_orders['id']} đã được tạo thành công!")

def update_oders(orders_list):
    while True:
        find_id = input("Nhập ID cần cập nhật: ").strip().upper()
        flag_found = False 

        for item in orders_list:
            if item['id'] == find_id:
                flag_found = True 
                if item['status'] == "Unpaid":
                    item['status'] = "Paid"
                    print(f"[Thành công]: Đơn hàng {find_id} đã được cập nhật thành 'Paid'!")
                else:
                    print(f"[Thông báo]: Đơn hàng {find_id} vốn đã được thanh toán trước đó (Paid)!")
                
                break 
        if flag_found:
            break
        else:
            print(f"[Lỗi]: Không tìm thấy mã đơn hàng {find_id} trong hệ thống! Vui lòng nhập lại.")

def caculate(orders_list):
    total = 0
    for item in orders_list:
        if item['status'] == 'Paid':
            total += item['price']
    if total >= 100000000:
        vat = total * 0.05
        print('Tỷ lệ chiết khấu áp dụng: 5%')
        print(f'Số tiền chiết khấu đại lý nhận lại: {vat:,}')
    else:
        print('Tỷ lệ chiết khấu áp dụng: 0%')
        print(f'Số tiền chiết khấu đại lý nhận lại: {total:,}')

while True:
    print("""
====== QUẢN LÝ ĐƠN HÀNG AGENT ORDER ======
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình
""")
    choice = int(input("Nhập lựa chọn: "))

    match choice:
        case 1:
            display_menu(orders)
        case 2:
            add_oders(orders)
        case 3:
            update_oders(orders)
        case 4:
            caculate(orders)
        case 5:
            print("Thoát chương trình !!")
            break
        case _:
            print("Nhập lại lựa chọn !")