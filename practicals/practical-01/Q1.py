# 1. Read a file containing student names (one per line) and store them in a list
f = open("stud.txt", "r")
lines = f.readlines()
print(lines)
f.close()
