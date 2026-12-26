# Question 6: Seek Practice
with open("myfile.txt", "r") as file:
    file.seek(10)  # move position of file cursor to the 10th index
    print(file.read(6))