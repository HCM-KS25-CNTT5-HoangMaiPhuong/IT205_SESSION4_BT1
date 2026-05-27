total_cost = int(input("Nhập vào tổng số tiền ban đầu:"))
discount = 0
if total_cost >= 500000:
    discount = total_cost / 10

print("Số tiền khách phải trả:", total_cost - discount)
print("Số tiền được giảm giá:",discount)