#------ My Snack Shop ------#
# Part 1 - Types Of Data
snack_name = "Chips"  # str - text
price = 1.50          # float - decimals
quantity = 10         # int - whole number
is_available = True   # bool - True Or False

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_available))

# Part 2 - Arithematic Operators #
total = price * quantity
print("Total Value: $", total)
Final_bill = total - 2
print("After Discount: $", Final_bill)

# Part 3 - Comparison Operators #
print("Is the price under 2$", price < 2)
print("More than 5 in stock?", quantity > 5)
print("Is price exactly 1.50$", price == 1.50)

# Part 4 - String Operations #
shop_name = "Quick" + "Bites" # String concatination / joining
print("Shop name: ", shop_name)
print("Letter in shop name: ", len(shop_name))
print("First letter: ",shop_name[0])

# Part 5 - Swapping Variables #
a = 5
b = 8

temp = a
a = b
b = temp

print("After swapping")
print("a = ", a)
print ("b = ", b)