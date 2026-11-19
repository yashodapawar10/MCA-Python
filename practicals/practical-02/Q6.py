#Q6.Create a decorator named execution_time() that:
#Displays a message before function execution.
#Executes the function.
#Displays a message after function execution.
#Apply this decorator to a function that calculates the factorial of a number.

import math

def execution_time(func):
    def wrapper(*args, **kwargs):
        print("Function Started")
        result = func(*args, **kwargs)
        print(f"Factorial={result}")
        print("Function Finished")
        return result
    return wrapper

@execution_time
def calculate_factorial(n):
    return math.factorial(n)

calculate_factorial(7)