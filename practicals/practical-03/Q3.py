# ==========================================
# Q3. Online Shopping Order Management System
# ==========================================

import threading
import time

# Custom exception class
class OrderError(Exception):
    pass


# class for online shopping order
class Order:
    def __init__(self, order_id="", product_name="", quantity=0, price=0.0):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.price = price

    # Accept and validate order details
    def accept(self):
        try:
            self.order_id = input("Enter order ID: ")
            if not self.order_id.isdigit():
                raise OrderError("Order ID should be numeric")

            self.product_name = input("Enter product name: ")
            if not self.product_name:
                raise OrderError("Product name cannot be empty")

            self.quantity = int(input("Enter quantity: "))
            if self.quantity <= 0:
                raise OrderError("Quantity must be greater than zero")

            self.price = float(input("Enter product price: "))
            if self.price <= 0:
                raise OrderError("Price must be greater than zero")

            return True
        except OrderError as e:
            print("Error:", e)
            return False
        except ValueError:
            print("Error: Invalid input type. Please enter numeric values for quantity and price.")
            return False

    # calculate total bill
    def total_amount(self):
        return self.quantity * self.price

    # Thread 1: order processing
    def process_order(self):
        print("\n[Order processing thread started]")
        print(f"Order ID: {self.order_id}")
        print(f"Product Name: {self.product_name}")
        print(f"Quantity: {self.quantity}")
        print(f"Total amount: {self.total_amount()}")
        print("Status : Order confirmed")

    # Thread 2: Delivery/dispatch notification
    def dispatch_order(self):
        time.sleep(1)
        print("\n[Dispatch thread started]")
        print(f"Order {self.order_id} ({self.product_name}) has been packed and dispatched.")


# Main execution
O = Order()
if O.accept():
    # 2. Create two threads
    t1 = threading.Thread(target=O.process_order)
    t2 = threading.Thread(target=O.dispatch_order)

    # start both threads
    t1.start()
    t2.start()

    # wait for both threads to finish
    t1.join()
    t2.join()