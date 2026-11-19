#Q5. Map, Filter and Reduce (4 Marks)
#Given: numbers = [1,2,3,4,5,6,7,8,9,10] 
# #Perform the following operations:
#1. Use map() to generate squares of all numbers.
#2. Use filter() to extract even numbers.
#3. Use reduce() to calculate the sum of all numbers.
#Display all results.

from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = list(map(lambda x: x ** 2, numbers))  # 1. map to generate squares
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))  # 2. Filter to extract even numbers
total_sum = reduce(lambda x, y: x + y, numbers)  # 3. Reduce to calculate sum

print("Squares: ", squares)
print("Even Numbers: ", even_numbers)
print("Sum: ", total_sum)