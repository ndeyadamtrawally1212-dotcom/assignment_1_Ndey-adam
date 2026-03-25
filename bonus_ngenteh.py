# Ngenteh Naming Ceremony Budget Planner

print("=== Ngenteh Naming Ceremony Budget Planner ===")

# Family name
family_name = input("Enter family name:")

# Number of Guest with  Validation
num_guests = int(input("Expected guests (10-500):"))
while num_guests < 10 or num_guests > 500:
    print(" Guests must be between 10 and 500!")
    num_guest = int(input("Try again:"))

# Ceremony type validation
ceremony_type = input("Ceremony type (simple / standard / grand):").lower()

while ceremony_type not in ["simple", "standard", "grand"]:
    print(" Invalid ceremony type!")
    ceremony_type = input("Enter simple, standard, or grand:").lower()

    # Monthly income
    income = float(input("Enter monthly household income (D):"))

    # Cost calculation
    if ceremony_type == "simple":
       Food = 50 * num_guests
       Kola = 500
       Fabric = 300
       Imam = 500
       Drinks = 0
       Canopy = 0
       Sound = 0

    elif ceremony_type =="standard":
        Food = 80 * num_guests
        Kola = 1000
        Fabric = 1200
        Imam = 1000
        Drinks = 15 * num_guests
        Canopy = 0
        Sound = 0

    elif ceremony_type == "grand":
        Food = 120 * num_guests
        Kola = 2500
        Fabric = 3500
        Imam = 2000
        Drinks = 25 * num_guests
        Canopy = 3000
        Sound = 1500

        # Total Cost
        total_cost = Fabric + Kola + Imam + Drinks + Canopy + Sound

        # Output
        print("\n====== Budget Summary ======")
        print("Family:", family_name)
        print("Guests:", num_guests)
        print("Ceremony type:", ceremony_type.capitalize())
        print("Total Cost: D", total_cost)

        # Check affordability
        if total_cost <= income:
            print(" The ceremony is affordable with your monthly income.")
        else:
            print(" Warning: The ceremony cost is higher than your monthly income.")



