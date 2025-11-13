import re
num = input("Enter mobile number: ")
pattern = r'^[789]\d{9}$'

if re.match(pattern, num):
    print("Valid mobile number")
else:
    print("Invalid mobile number")
