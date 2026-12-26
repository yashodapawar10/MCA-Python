# ==========================================
# Q1. Movie Ticket Booking System
# ==========================================

class BookingError(Exception):
    pass


class M_T_B:
    def __init__(self, name="", num_tickets=0, price=0):
        self.name = name
        self.num_tickets = num_tickets
        self.price = price

    # 1. Accept the following details from the user: Customer Name, Number of Tickets, Ticket Price
    def accept(self):
        try:
            self.name = input("Enter name: ")
            if not self.name:
                raise BookingError("Customer name cannot be empty")

            self.num_tickets = int(input("Enter number of tickets: "))
            if self.num_tickets <= 0:
                raise BookingError("Tickets should be greater than zero")

            self.price = float(input("Enter price of tickets: "))
            if self.price <= 0:
                raise BookingError("Price should not be zero")

            return True  # input succeeded
        except BookingError as e:
            print("Error:", e)
            return False
        except ValueError:
            print("Error: Invalid input type. Please enter numbers for tickets and price.")
            return False

    # 2. Calculate and display the total ticket cost.
    def Total_ticket_cost(self):
        return self.num_tickets * self.price

    def display(self):
        print("\nBooking Details: ")
        print(f"Customer Name: {self.name}\nTickets Booked: {self.num_tickets}\nTicket Price: {self.price}")
        print(f"Total Ticket Cost: {self.Total_ticket_cost()}")


M = M_T_B()
if M.accept():
    M.display()  # only display details if there were no input errors