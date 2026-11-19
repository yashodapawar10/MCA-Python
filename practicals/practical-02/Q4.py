#Q4. Employee Salary Calculator using Function Arguments (4 Marks)
#Create a function:
#calculate_salary(basic_salary, bonus=2000) #Thefunction should calculate and display:
#Total Salary = Basic Salary + Bonus

def calculate_salary(basic_salary, bonus=2000):
    total_salary = basic_salary + bonus
    return total_salary

emp1 = calculate_salary(40000, 2000)  # 1. Positional Argument
emp2 = calculate_salary(basic_salary=25000, bonus=5000)  # 2. Keyword Argument
emp3 = calculate_salary(20000)  # 3. Default Argument (bonus defaults to 2000)

print("Employee 1 Salary: ", emp1)
print("Employee 2 Salary: ", emp2)
print("Employee 3 Salary: ", emp3)