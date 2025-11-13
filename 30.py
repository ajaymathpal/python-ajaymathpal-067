amounts = []
n = int(input("Enter number of transactions: "))

for i in range(n):
    val = float(input("Enter transaction amount: "))
    amounts.append(val)

total = sum(amounts)
avg = total / len(amounts)

print("Average transaction amount:", avg)
print("Possible anomalies:")

for a in amounts:
    if a > avg * 2 or a < avg * 0.5:
        print(a)
