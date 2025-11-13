f = open("text.txt", "r")
text = f.read()
freq = {}

for ch in text:
    if ch in freq:
        freq[ch] = freq[ch] + 1
    else:
        freq[ch] = 1

for k in freq:
    print(k, ":", freq[k])

f.close()
