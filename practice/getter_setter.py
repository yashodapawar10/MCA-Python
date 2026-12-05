class Student:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

s = Student("Yashoda")

print("Name:", s.get_name())

s.set_name("Pawar")

print("Updated Name:", s.get_name())