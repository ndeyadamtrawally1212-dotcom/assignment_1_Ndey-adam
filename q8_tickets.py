#q8_tickets.py

print("======================================")
print("GAMBIA CULTURAL FESTIVALS 2026    ")
print("Independence stadium")
print("March 15, 2026")
print("======================================")

print("Ticket Prices:")
print("VIP: D2500 (50 available)")
print("Regular: 800 (200 available)")
print("Student: D400 (100 available)")
print("----------------------------------------")

# Collect inputs
name = input("Customer name:")
age = int (input("Age:"))
category = input("Ticket category (VIP/Regular/Student):").lower()
tickets = int(input("Number of tickets (max 5):"))
ref = input("Bookings reference code:")
payment = input("Payment method (cash/wave/card):").lower()

# Validation
if category not in["vip","regular","student"]:
    print("Error: Invalid ticket category.")
elif tickets < 1 or tickets > 5:
    print("Errors: You can only book 1-5 tickets.")
elif payment not in ["cash","wave", "card"]:
    print("Error: invalid payment method.")
elif category == "student" and (age < 16 or age > 25):
    print("Error: Student tickets require age 16-25.")
else:
 # ticket prices
 if category == "vip":
    price = 2500
 elif category == "regular":
    price = 800
 else:
    price = 400
    
    total = price * tickets

    # Group discount
 if tickets >= 4:
    total = total * 0.85
    group_discount = "15% group discount applied"
 else:
    group_discount = "No group discount"

    # Early bird discount
    if ref.upper().startswith("EB"):
       total = total * 0.95
       early_discount = "No early bird discount"

    # Wave cashback
       cashback = 0
       if payment == "wave":
          cashback = 50
          total = max(0, total - cashback)
          total = round(total)

    # Receipt
print("\n==================================")
print("     BOOKING RECEIPT                ") 
print("====================================")
print(f"Customer:      {name}")
print(f"Category:       {category.capitalize()}")
print(f"Tickets:        {tickets}")
print(f"Price per ticket:    D{price}")
print(f"Subtotal:          D{price * tickets}")
print(group_discount)
print(early_discount)
      
if payment == "wave":
   print("Wave cashback: -D50")

print("-----------------------------------------")
print(f"TOTAL TO PAY:   D{total}")

if category == "vip":
   print("VIP benefits: Free parking included")

   print(f"Payment method: {payment}")
   print("========================================")
