income = float(input("Enter total annual income: "))
mf = float(input("Enter mutual funds investment: "))
nps = float(input("Enter NPS investment: "))
shares = float(input("Enter shares investment: "))
loan = float(input("Enter house loan interest: "))
fd = float(input("Enter fixed deposit: "))
ulip = float(input("Enter ULIP: "))
insurance = float(input("Enter insurance: "))
nsc = float(input("Enter NSC: "))
ppf = float(input("Enter PPF: "))

deduction = mf + nps + shares + loan + fd + ulip + insurance + nsc + ppf
taxable = income - deduction

if taxable <= 250000:
    tax = 0
elif taxable <= 500000:
    tax = (taxable - 250000) * 0.05
elif taxable <= 1000000:
    tax = 12500 + (taxable - 500000) * 0.2
else:
    tax = 112500 + (taxable - 1000000) * 0.3

print("Taxable Income:", taxable)
print("Income Tax:", tax)
