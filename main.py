
# khai báo lớn vô cùng và bé vô cùng
max_value = float("inf")
min_value = float("-inf")


# nhập vao số hóa đơn cần kiểm tra
while True:
    try:
        number_of_bills = int(input("Nhập vào số hóa đơn cần kiểm tra: "))
        if number_of_bills <= 0:
            print("Không được nhập số bé hơn 0")
            continue
        else:
            break
    except ValueError:
        print("không được nhập vào string")

# nhập vào bill
for bill in range(1, number_of_bills + 1):

    while True:
        try:
            current_bill_value = float(
                input(f"Nhập giá trị hóa đơn thứ {bill}: ")
            )

            if current_bill_value <= 0:
                print("LỖI: Giá trị hóa đơn phải lớn hơn 0")
                continue

            break

        except ValueError:
            print("LỖI: Vui lòng nhập số hợp lệ")

    # cập nhật Max
    if current_bill_value > max_value:
        max_value = current_bill_value

    # cập nhật min
    if current_bill_value < min_value:
        min_value = current_bill_value



# =========================
# KẾT QUẢ
# =========================
print("\n--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_value} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_value} VND")