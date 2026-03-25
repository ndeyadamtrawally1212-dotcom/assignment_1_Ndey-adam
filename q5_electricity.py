# q5_electricity.py

print("=======================================")
print("  NAWEC ELECTRICITY BILL CALCULATOR")
print("========================================")

#1.Get user details
name = input("Enter your name:")
units = int(input("Enter units consumed:"))

#2 Calculate unit charges using tiered pricing
if units <= 100:
    unit_charges = units * 4.00
elif units <= 300:
    first_100 = 100 * 4.00
    remaining =( units - 100) * 6.50
    unit_charges = first_100  + remaining
else:
    first_100 = 100 * 4.00
    next_200 =200 * 6.50
    remaining =(units - 300) * 6.50
    unit_charges = first_100 + next_200 + remaining

    #3 Service charges
    service_charge = 150.00

    #4 Calculate subtotal and Tax
    subtotal = unit_charges +  service_charge
    tax = subtotal * 0.05
    total = subtotal + tax

    print("\n=============================")
    print("        ELECTRICITY BILL         ")
    print("================================")
    print(f"Customer Name:{name}")
    print(f"Units Consumed:{units}")
    print("----------------------------------")
    print(f"Units Charge: D{unit_charges:.2f}")
    print(f"Service Charge: D{service_charge:.2f}")
    print(f"Subtotal: D{subtotal:.2f}")
    print(f"Tax (5%) : D{tax:.2f}")
    print("------------------------------------")
    print(f"TOTAL AMOUNT: D{total:.2f}")     
    print("===================================") 