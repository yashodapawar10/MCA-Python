# 4. Save the filtered names (longer than 5 characters) into a new file
f1 = open("stud.txt", "r")
lines = f1.readlines()
f2 = open("new.txt", "a")
for i in lines:
    if (len(i) - 1) > 5:
        f2.write(i)
f1.close()
f2.close()
