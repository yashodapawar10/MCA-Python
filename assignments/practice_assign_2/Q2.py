# Question 2: Write and Read Back
with open("magic.txt", "w") as file:  # write to the file
    file.write("Welcome to the magical world of python")

with open("magic.txt", "r") as file:  # open and read the content
    content = file.read()
    print(content)