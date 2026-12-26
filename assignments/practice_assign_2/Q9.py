# Question 9: Word Frequency Counter
word_count = {}
with open("myfile.txt", "r") as file:  # open and read the content
    content = file.read()
    words = content.lower().split()
    for word in words:
        word = word.strip(".,?!;: ()\"'")
        if word:
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1
print(word_count)