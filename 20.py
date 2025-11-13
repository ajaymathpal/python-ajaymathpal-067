f = open("lines.txt", "r")
lines = f.readlines()

for line in lines:
    line = line.strip()
    print(line[::-1])

f.close()
