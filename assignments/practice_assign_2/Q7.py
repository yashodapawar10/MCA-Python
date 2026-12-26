# Question 7: Line Numbering
with open("myfile.txt", "r") as file:
    for line_num, line in enumerate(file, start=1):  # Loop through the lines in file
        print(f"{line_num}: {line}", end="")