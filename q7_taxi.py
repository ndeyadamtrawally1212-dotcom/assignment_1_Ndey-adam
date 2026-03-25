# q7_taxi.py

print("============================")
print("   AFRA TAXI FARE SYSTEM     ")
print("=============================")

#----Collect input---
name = input("passenger name: ")
age = int(input("Age:"))
zone = int(input("Zone (1-4):"))
hour = int(input("Current hour(o-23):"))
student = input("Are you a student?(yes/no):").lower()

# ----Validate inputs ---
if zone < 1 or zone > 4:
    print("Error: Zone must be between 1 and 4.")
elif hour < 0 or hour > 23:
    print("Error: Hour must be between 0 and 23.")
else:
 if zone == 1:
    base_fare = 25
    zone_name = "within area"
 elif zone == 2:
    base_fare = 50
    zone_name = "Adjacent areas"
 elif zone == 3:
    base_fare = 80
    zone_name = "Long distance"
 else:
    base_fare = 150
    zone_name = "Cross region"

    adjusted_fare = base_fare

        # --- Time adjustment ----
if 6 <= hour < 9: #morning rush
     adjusted_fare = base_fare * 1.15
     time_label = " Morning rush (+15%)"
elif 9 <= hour < 17: # normal hours
     adjusted_fare = base_fare
     time_label = "Evening rush (15%)"
else: #night
     adjusted_fare = base_fare * 1.25
     time_label = "Night (+25%)"

     # ----Discount rules ---
     discount = 0
     discount_label = "No discount"

if age < 5:
    final_fare = 0
    discount_label = "Child (free)"
elif age >= 60:
         discount = adjusted_fare - discount
         discount_label = "Senior (15%)"
elif student == "yes":
    discount = adjusted_fare * 0.10
    final_fare = adjusted_fare - discount
    discount_label = "Student (10%)"
else:
    final_fare = adjusted_fare
    final_fare = round(final_fare)

    # ----Output----
print("\n==================================")
print("       FARE BREAKDOWN     ")
print("=====================================")
print(f"Passenger:   {name}")
print(f"Zone:     {zone}")
print(f"Base Fare:        D{base_fare}")
print(f"Time Adjustment:    {time_label}")
print(f"Adjusted Fare:  D{adjusted_fare:.2f}")
print(f"Discount Applied:   {discount_label}")
print(f"Final Fare(rounded):   D{final_fare}")
print("==========================================")


