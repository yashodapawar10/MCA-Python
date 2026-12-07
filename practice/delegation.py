class Printer:
    def print_data(self, data):
        print("Printing:", data)

class Computer:
    def __init__(self):
        self.printer = Printer()

    def print_document(self, data):
        self.printer.print_data(data)

c = Computer()
c.print_document("Python Practical")