def check_number(lst, num):
    for i in lst:
        if i == num:
            return True
    return False

a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
n = int(input("Enter number to check: "))
print(check_number(a, n))
