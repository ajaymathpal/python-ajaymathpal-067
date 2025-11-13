people = []
n = int(input("Enter number of people: "))

for i in range(n):
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (m): "))
    bmi = weight / (height * height)
    people.append((name, age, weight, height, bmi))

under = 0
normal = 0
over = 0
obese = 0

for p in people:
    name, age, weight, height, bmi = p
    if bmi < 18.5:
        cat = "Underweight"
        under = under + 1
    elif bmi < 25:
        cat = "Normal"
        normal = normal + 1
    elif bmi < 30:
        cat = "Overweight"
        over = over + 1
    else:
        cat = "Obese"
        obese = obese + 1
    print(name, "BMI:", round(bmi, 2), "-", cat)

print("Underweight:", under)
print("Normal:", normal)
print("Overweight:", over)
print("Obese:", obese)
