try:
    name = input("Enter your name: ")
    if name == "Rahul":
        raise Exception("Access denied")
    print("Hello", name)
except Exception as e:
    print(e)
    print("Please quit the program")
