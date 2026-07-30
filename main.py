print("===== Library Management System =====")

student = input("Enter Student Name: ")
book = input("Enter Book Name: ")
days = int(input("Enter Number of Days: "))

print("\n===== Library Report =====")
print("Student Name :", student)
print("Book Name    :", book)
print("Days Borrowed:", days)

if days <= 7:
    print("Fine Amount  : Rs.0")
else:
    fine = (days - 7) * 10
    print("Fine Amount  : Rs.", fine)