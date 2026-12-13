# 8. String Analysis
f = open("stud.txt", "r")
lines = f.readlines()

for i in lines:
    print("Name:", i, "Length:", len(i) - 1)  # length of name

for i in lines:
    print("First character:", i[0])
    print("Last character:", i[len(i) - 2])

for i in lines:
    rev = i[::-1]
    print(i, "is palindrome?:", i == rev)

f.close()
