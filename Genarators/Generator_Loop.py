# Generator that yields numbers from 1 to 5

def count_numbers():
    for i in range(1, 6):
        yield i   # Pause here and return value

gen = count_numbers()

for num in gen:
    print(num)
