# Question 4: Print Specific Line
with open("myfile.txt", "r") as file:  # open and read the content
    lines = file.readlines()  # reads all the lines into list
    if len(lines) >= 3:  # checking if file actually has atleast 3 lines
        print(lines[2].strip())  # index 2 = 3rd line as its 0-indexed list
    else:
        print("File contains less than 3 lines")