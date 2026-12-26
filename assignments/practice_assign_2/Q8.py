# Question 8: Reverse File Content
with open("myfile.txt", "r") as file:  # open and read the content
    lines = file.readlines()  # reads all the lines into list

with open("reversed.txt", "w") as target_file:
    for i in lines[::-1]:
        for j in i[::-1]:
            target_file.write(j)