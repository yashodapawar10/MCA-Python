#Q1. Function Scope and Built-in Functions (2 Marks) 
#Write a function analyze_numbers() that accepts a list of numbers and displays:
#1. Maximum value
#2. Minimum value
#3. Sum of all values
#4. Average value

def analyze_numbers(numbers):
    print("Maximum=", max(numbers))
    print("Minimum=", min(numbers))
    print("Sum=", sum(numbers))
    print("Average=", sum(numbers) / len(numbers))

n = int(input("Enter number of elements to enter: "))
numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
print(numbers)
analyze_numbers(numbers)