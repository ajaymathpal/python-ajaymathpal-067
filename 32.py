n = int(input("Enter number of samples: "))

for i in range(n):
    place = input("Enter place: ")
    ph = float(input("Enter pH: "))
    turbidity = float(input("Enter turbidity: "))
    temp = float(input("Enter temperature: "))
    tds = float(input("Enter TDS: "))

    print(place)
    if ph < 6.5 or ph > 8.5:
        print("pH out of range")
    if turbidity > 5:
        print("High turbidity")
    if temp > 40:
        print("High temperature")
    if tds > 500:
        print("High TDS level")
