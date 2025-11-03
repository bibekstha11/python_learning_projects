def announc(func):
    def wrappe():
        print("About to run the function!")
        func()
        print("Just ran the function!")
    return wrappe

@announc
def greet():
    print("Hello from greet()")

greet()
