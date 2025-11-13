f = open("sample.txt", "w")
f.write("Hello students\nWelcome to Python programming")
f.close()

f = open("sample.txt", "r")
data = f.read()
print(data)
f.close()
