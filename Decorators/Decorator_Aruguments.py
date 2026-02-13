def decorator(func):
    def wrapper(name):
        print("Welcome message")
        func(name)
        print("Goodbye message")
    return wrapper

@decorator
def greet(name):
    print("Hello", name)

greet("Mani")
