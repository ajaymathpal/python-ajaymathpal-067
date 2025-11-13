known_words = ["this", "is", "a", "sample", "text", "file", "python", "program"]

filename = input("Enter filename: ")

try:
    f = open(filename, "r")
    data = f.read()
    words = data.split()
    print("Misspelled words:")
    for w in words:
        word = w.strip(",.!?").lower()
        if word not in known_words:
            print(word)
    f.close()
except FileNotFoundError:
    print("File not found")
