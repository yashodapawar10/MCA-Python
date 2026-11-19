#Q3. Math and Random Module (2 Marks) 
# Write a program that:
# Generates a random number between 1 and 100.
# Finds its square root using the math module.

import random
import math

rand_num = random.randint(1, 100)
sq_root = math.sqrt(rand_num)
print(f"Random Number: {rand_num}")
print(f"Square Root: {sq_root}")