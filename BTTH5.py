total_revenue = 0     
total_invoices = 0     
large_invoices = 0    
while True:
    try:
        amount = int(input(f"Khách hàng {total_invoices + 1} - Nhập giá trị hóa đơn: "))
        if amount < 0:
            print(" Giá trị không hợp lệ!")
            continue
        total_revenue += amount
        total_invoices += 1
        if amount >= 1_000_000:
            large_invoices += 1
        choice = input("Có muốn nhập tiếp không? (C/K): ").strip().upper()
        if choice == 'K':
            break
    except ValueError:
        print(" Vui lòng nhập số nguyên hợp lệ!")
print("--- BÁO CÁO DOANH THU CUỐI NGÀY ---")

if total_invoices == 0:
    print("Chưa có hóa đơn nào.")
else:
    print(f"Tổng số hóa đơn đã xử lý: {total_invoices} hóa đơn.")
    print(f"Tổng doanh thu hôm nay: {total_revenue} VND")
    print(f"Số hóa đơn lớn (>= 1,000,000 VND): {large_invoices} hóa đơn.")
    percentage = (large_invoices / total_invoices) * 100
    print(f"Tỷ lệ hóa đơn lớn: {percentage}")
    
          