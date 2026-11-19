#Q2. Lambda Function (2 Marks) 
#Create a lambda function to calculate the square of a number.
#Accept a number from the user and display its square.

square = lambda x: x ** 2
num = int(input("Enter a number: "))
print(square(num))