def multiply(a, b):
    return a * b

def square(n):
    return n * n

def subtract_from_base(n, base):
    return base - n

while True:
    print("1. Multiply two numbers")
    print("2. Square a number")
    print("3. Subtract from base (100, 1000 etc.)")
    print("4. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result:", multiply(a, b))
    elif choice == 2:
        n = int(input("Enter number: "))
        print("Result:", square(n))
    elif choice == 3:
        n = int(input("Enter number: "))
        base = int(input("Enter base: "))
        print("Result:", subtract_from_base(n, base))
    elif choice == 4:
        break
