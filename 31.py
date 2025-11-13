people = []
n = int(input("Enter number of patients: "))

for i in range(n):
    name = input("Enter name: ")
    bp = int(input("Enter BP: "))
    sugar = int(input("Enter sugar level: "))
    heart = int(input("Enter heart rate: "))
    people.append((name, bp, sugar, heart))

for p in people:
    name, bp, sugar, heart = p
    print(name)
    if bp > 140:
        print("High BP Alert")
    if sugar > 180:
        print("High Sugar Alert")
    if heart > 100:
        print("High Heart Rate Alert")
