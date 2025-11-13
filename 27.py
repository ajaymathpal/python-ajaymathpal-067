def value(ch):
    ch = ch.lower()
    if ch.isalpha():
        return ord(ch) - 96
    else:
        return 0

def reduce_number(n):
    while n > 9 and n not in [11, 22]:
        s = 0
        for d in str(n):
            s = s + int(d)
        n = s
    return n

def meaning(n):
    if n == 1:
        return "Leader"
    elif n == 2:
        return "Diplomatic"
    elif n == 3:
        return "Creative"
    elif n == 4:
        return "Practical"
    elif n == 5:
        return "Adventurous"
    elif n == 6:
        return "Caring"
    elif n == 7:
        return "Spiritual"
    elif n == 8:
        return "Powerful"
    elif n == 9:
        return "Humanitarian"
    elif n == 11:
        return "Visionary"
    elif n == 22:
        return "Master Builder"
    else:
        return "Unknown"

n = int(input("Enter number of names: "))

for i in range(n):
    name = input("Enter name: ")
    total = 0
    for c in name:
        total = total + value(c)
    num = reduce_number(total)
    print(name, "Number:", num, "-", meaning(num))
