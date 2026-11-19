#Q7. Generator and Datetime Module (3 Marks)
#Create a generator function that generates dates for the next 7 days starting from today's date.
#Use the datetime module.

from datetime import date, timedelta

def days():
    today = date.today()
    for i in range(7):
        yield today + timedelta(days=i)

for d in days():
    print(d)