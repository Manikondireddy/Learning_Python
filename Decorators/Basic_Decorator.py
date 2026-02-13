# A decorator is a function that adds extra functionality to another function without modifying its original code.

# Creating decorator
def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()   # Calling original function
        print("After function execution")
    return wrapper

# Applying decorator
@my_decorator
def say_hello():
    print("Hello Mani")

say_hello()
