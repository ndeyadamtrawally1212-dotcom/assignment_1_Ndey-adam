# q6_sims_register.property
 
print("==============================")
print("    SIM CARD REGISTRATION     ")
print("==============================")

# Collect inputs
name = input("Full name:")
age = int(input("Age:"))
id_type = input("ID type (national_id/passport/voter_card):")
id_number = input("ID number:")
phone = input("Phone number:")

errors_found = 0

print("\n===============================")

#------ VALIDATIONS -------

# Name must be atleast 2 words
if " " not in name.strip():
    print("* Error: Name must contain at least 2 words")
    errors_found += 1

    # Age must be 15 older
if age < 15:
    print("Error: Must be 15 or older to register.")
    errors_found += 1

# ID type must be valid
valid_ids = ["national_id", "passport", "voter_card"]
if id_type.lower()not in valid_ids:
     print("Error: ID type must be national_id, passport, or voter_card")
     errors_found +=1
        

# ID number must be atleast 6 characters
if len(id_number) < 6:
    print("Error: ID number must be at least 6 characters long.")
    errors_found += 1

# Phone check (7 digits and valid starting number)
valid_starts = [ "7", "3", "5", "6", "2", "8"]

if len(phone)!= 7:
    print("Errors: Phone number must be exactly 7 digits.")
    errors_found += 1
elif not phone.isdigit():
    print("Errors: Phone number must be contain only digits.")
    errors_found += 1
elif phone[0] not in valid_starts:
    print("Error: phone number must start with 7, 3, 5 , 6, 2 or 8")
    errors_found += 1

# FINAL RESULTS
if errors_found == 0:
    print("\n REGISTRATION SUCCESSFUL!")
    print("================================")
    print(f"Name:   {name}")
    print(f"Age   {age}")
    print(f"ID type:  {id_type}")
    print(f"ID NO: {id_number}")
    print(f"Phone:     {phone}")
    print("=================================")
else:
    print(f"\n{errors_found} error(s) found. Registration failed.")