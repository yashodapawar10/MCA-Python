class AgeError(Exception):
    pass

age = int(input("Enter age: "))

try:
    if age < 18:
        raise AgeError("Not eligible")
    else:
        print("Eligible")

except AgeError as e:
    print(e)