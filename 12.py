import random
num = random.randint(1, 9)
guess = int(input("Guess a number between 1 and 9: "))
if guess == num:
    print("Exactly right")
elif guess < num:
    print("Too low")
else:
    print("Too high")
