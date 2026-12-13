# 6. Print names that contain the letter "a"
f = open("stud.txt", "r")
lines = f.readlines()
for i in lines:
    if 'a' in i:
        print(i)
f.close()
