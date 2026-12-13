# 2. Print names longer than 5 characters.
f = open("stud.txt", "r")
lines = f.readlines()
for i in lines:
    if (len(i) - 1) > 5:
        print(i)
f.close()
