print("Movie Ticket Caluclator")

movie = input("Enter movie name: ")
ticket_price= int(input("enter the price of the ticket: "))
number_of_tickets= int(input("enter the number of tickets: "))

total_bill = ticket_price * number_of_tickets

print("movie name:", movie)
print("ticket price:", ticket_price)
print("number of tickets:", number_of_tickets)
print("total bill: $", total_bill)