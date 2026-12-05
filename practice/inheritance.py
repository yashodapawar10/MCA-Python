class Person:
    def display(self):
        print("I am a person")

class Student(Person):
    def show(self):
        print("I am a student")

s = Student()
s.display()
s.show()