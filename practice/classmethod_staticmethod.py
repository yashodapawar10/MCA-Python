class Student:
    college = "MES IMCC"

    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    @staticmethod
    def greet():
        print("Welcome to Python")

Student.show_college()
Student.greet()