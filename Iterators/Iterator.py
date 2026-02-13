# An iterator is an object that allows you to traverse through elements one by one.
numbers = [10, 20, 30]

# Create iterator
my_iter = iter(numbers)

print(next(my_iter))  # First value
print(next(my_iter))  # Second value
print(next(my_iter))  # Third value
