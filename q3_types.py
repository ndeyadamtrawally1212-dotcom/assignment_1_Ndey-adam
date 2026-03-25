# Type Inspector

town_name = "Bakau"
temperature = 33.5
num_students = 28
is_raining = False
bus_fare = "50"

print(f'"{town_name}" is a {type(town_name)}')
print(f'{temperature} is a{type(temperature)}')
print(f'{num_students} is a {type(num_students)}')
print(f'{is_raining} is a {type( is_raining)}')
print(f'"{bus_fare}" is a {type(bus_fare)}')

bus_fare_as_int =int(bus_fare)
print(f'{bus_fare_as_int * 2}')

temperature_as_int = int(temperature)
print(f"temperature: {temperature_as_int}")
# when converting a float like 33.5 to an integer, It does NOT round the number so, 33.5 becomes 33

num_students_as_float = float(num_students)
print(f"num_students ({num_students}:{num_students_as_float})")

is_raining = int(is_raining)
print(f"is raining ({is_raining}:{ is_raining}")

bool_0 = False
bool_42 = True
print(f"0: {False}")
print(f"42:{True}")