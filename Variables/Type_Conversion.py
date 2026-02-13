# Storing number as string
num = "100"

# Checking type before conversion
print("Before conversion:", num)
print("Type:", type(num))   
num = int(num) + 50   # int() converts string → integer

# Checking type after conversion
print("After conversion:", num)
print("Type:", type(num))
