inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]
def show_inventory():
    print("\n--- DANH SÁCH HÀNG TỒN KHO ---")
    print(f'{"id":<10} | {"Tên hàng hóa":<20} | {"Số lượng tồn kho":<15}')
    print("-" *60)
    for item in inventory:
        print(f"{item['id']:<10} | {item['name']:<20} |{item['quantity']:<15}")
def add_inventory():
    new_id = input("Nhập mã hàng hóa mới: ")
    if not new_id:
        print("mã hàng hóa không được để trống! ")
        return
    is_exits = False
    for item in inventory:
        if item['id'] == new_id:
            is_exits = True
    if is_exits:
        print("mã hàng hóa bị trùng hãy nhập lại ")
        return
    new_name = input("Nhập tên hàng hóa: ")
    new_quantity = int(input("Nhập số lượng tồn kho: "))
    if new_quantity < 0:
        print("số lượng tồn kho không được nhỏ hơn 0!")
        return
    new_inventory = {
        'id': new_id,
        'name': new_name,
        'quantity': new_quantity
    }
    inventory.append(new_inventory)
    print("đã thêm hàng hóa thành công!")
def update_inventory():
    item_id = input("Nhập mã hàng hóa cần cập nhật: ")

    for item in inventory:
        if item['id'] == item_id:
            print("Đã tìm thấy hàng hóa")
            new_name = input("Nhập tên hàng hóa mới: ")
            new_quantity = int(input("Nhập số lượng tồn kho mới: "))
            if new_quantity < 0:
                print("Số lượng tồn kho không được nhỏ hơn 0")
                return
            item['name'] = new_name
            item['quantity'] = new_quantity

            print("Cập nhật thành công!")
            return
    print("Không tìm thấy mã hàng hóa cần tìm")
while True:
    choice = input('''
QUẢN LÝ KHO HÀNG - GROCERY STORE
=======================================
1. Xem danh sách hàng tôn kho
2. Nhập thêm hàng hóa mới
3. Cập nhật sô lượng tôn kho theo ID
4. Thoát chương trình
=======================================
Mời bạn nhập lựa chọn (1-4): 
''')
    match choice:
        case "1":
            show_inventory()
        case "2":
            add_inventory()
        case "3":
            update_inventory()
        case "4":
            print("Thoát chương trình thành công!")
            break
        case _:
            print("lựa chọn không hợp lệ!")