# 9. File + List + String Combined Challenge
f = open("stud.txt", "r")
lines = f.readlines()

rem = set(lines)
rem1 = list(rem)

for i in rem1:
    s = rem1.index(i)
    for j in rem1:
        p = rem1.index(j)
        if len(i) < len(j):
            temp = rem1[s]
            rem1[s] = rem1[p]
            rem1[p] = temp

print(rem1)
f.close()
