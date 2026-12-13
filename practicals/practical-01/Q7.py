# 7. Count word frequency in names (handle duplicates) and store results in a dict
f = open("freq.txt", "r")
word_count = {}
content = f.read()
words = content.lower().split()

for word in words:
    if word:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

print(word_count)
f.close()
