is_continue = ""
number = 1
order = 0
count = 0
total = 0

while is_continue != 'K':
    price = int(input(f"Khách hàng {number} - Nhập giá trị hóa đơn: "))

    order+=1
    total+=price
    
    if price >= 1000000:
        count+=1

    is_continue = "" # phải reset lại is_continue
    while is_continue != 'C' and is_continue != 'K':
        is_continue = input("Có muốn nhập tiếp không? (C/K): ").strip().upper()
        if is_continue == 'C':
            number+=1
        elif is_continue != 'K':
            print("Vui lòng nhập C để nhập tiếp hoặc K để thoát!")

avg = float(count/order)*100

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {number} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total} VND.")
print(f"Số hóa đơn lớn (>=1,000,000 VND): {count} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {avg:.1f}% trên tổng số hóa đơn.")