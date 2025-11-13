import datetime

try:
    d = int(input("Enter day: "))
    m = int(input("Enter month: "))
    y = int(input("Enter year: "))
    dob = datetime.date(y, m, d)
    name = input("Enter your name: ")
    print("Name:", name)
    print("Date of Birth:", dob)
except ValueError:
    print("Invalid date entered")
