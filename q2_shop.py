# Bantaba Shop Inventory
 
#Item quantities and Prices
bread_qty = 40
bread_price = 15

attaya_qty = 25
attaya_price = 85

sugar_qty = 20
sugar_price = 150

credit_qty = 10000
credit_price = 1

books_qty = 75
books_price = 20

# stock value per item
bread_value = bread_qty * bread_price
attaya_value = attaya_qty * attaya_price
sugar_value = sugar_qty * sugar_price
credit_value = credit_qty * credit_price
books_value = books_qty * books_price

# Total Inventory Value
total_value = (bread_value + attaya_value + sugar_value  + credit_value + books_value)

# Average Item Price
average_price = (bread_price + attaya_price + sugar_price + credit_price + books_price) / 5

# 5% Discount
discount_loss = total_value * 0.05
value_after_discount = total_value - discount_loss

# Formatted Output
print("=" * 50)
print(" BANTABA SHOP INVENTORY REPORT")
print("=" * 50)

print(f"{'Item': <20}{'QTY':>8}{'Price':>10}{'value':>12}")
print("=" * 50)

print(f"{'Bread':<20}{bread_qty:>8} {'D'+ str(bread_price):>10}{'D'+format(bread_value,','):>12}")
print(f"{'Attaya (tea)':<20}{attaya_qty:>8}{'D'+str(attaya_price):>10}{'D'+ format(attaya_value,','):>12}")
print(f"{'Sugar Cube(pack)': <20}{sugar_qty:>8}{'D' + str(sugar_price):>10}{'D' + format(sugar_value,','):>12}")
print(f"{'Phone Credit EVC':<20}{credit_qty:>8}{'D' + str(credit_price):>10}{'D' + format(credit_value, ',') :>12}")
print(f"{'Exercise books': <20} {books_qty:>8}{'D' + str(books_price):>10}{'D'+ format(books_value,','):>12}")

print("-" * 50)

print(f"{'Total inventory value':<30}{'D' + format(total_value,','):>20}")
print(f"{'Average item price':<30}{'D' + format(average_price,'.2f'):>20}")
print(f"{'Loss if 5% discount':<30}{'D' + format(discount_loss, ',.2f'):>20}")
print(f"{'Value after discount':<30}{'D'+ format(value_after_discount, ',.2f'):>20}")

print("=" * 50)


