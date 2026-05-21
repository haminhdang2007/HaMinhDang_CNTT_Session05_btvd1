branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

revenues = [[0] * month_count for _ in range(branch_count)]

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        revenues[branch - 1][month - 1] = revenue

print("\n-------------- Kết quả --------------")
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: {revenues[branch - 1][month - 1]} triệu đồng")