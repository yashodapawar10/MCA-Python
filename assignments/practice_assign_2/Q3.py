# Question 3: Count Characters
with open("magic.txt", "r") as file:  # open file in read mode
    content = file.read()
    total_characters = len(content)  # counts total no. of characters in the string
    print(total_characters)