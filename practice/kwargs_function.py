def student(**details):
    for key, value in details.items():
        print(key, ":", value)

student(name="Yashoda", age=22, course="MCA")