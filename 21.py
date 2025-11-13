f = open("data.txt", "r")
lines = f.readlines()
char_count = 0
word_count = 0
line_count = 0

for line in lines:
    line_count = line_count + 1
    char_count = char_count + len(line)
    words = line.split()
    word_count = word_count + len(words)

print("Lines:", line_count)
print("Words:", word_count)
print("Characters:", char_count)

f.close()
