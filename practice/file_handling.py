file = open("sample.txt", "w")
file.write("Welcome to Python Programming")
file.close()

file = open("sample.txt", "r")
print(file.read())
file.close()