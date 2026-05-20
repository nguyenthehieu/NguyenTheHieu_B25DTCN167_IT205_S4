total = 0
high = 0

for i in range(1, 8):
    rev = int(input(f"Nhập doanh thu ngày {i}: "))
    
    total += rev

    if rev >= 5000000:
        high += 1

avg = total / 7

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần: ", total, "VND")
print("Doanh thu trung bình mỗi ngày: ", int(avg), "VND")
print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): ", high)