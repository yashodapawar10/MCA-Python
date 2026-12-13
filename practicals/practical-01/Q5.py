# 5. Sort the list of names alphabetically and print them in ascending order
f = open("stud.txt", "r")
lines = f.readlines()
sort = sorted(lines)
print(sort)
f.close()
