amt = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if amt >= 500000:
    dis = amt * 0.10
else:
    dis = 0

pay = amt - dis

print("------ HÓA ĐƠN THANH TOÁN RIKKEI STORE ------")
print("Số tiền được giảm giá:", int(dis), "VND")
print("Tổng tiền khách phải trả:", int(pay), "VND")