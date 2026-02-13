def even_numbers(limit):
    for num in range(limit):
        if num % 2 == 0:
            yield num

gen = even_numbers(10)

print(list(gen))  # Convert generator to list
