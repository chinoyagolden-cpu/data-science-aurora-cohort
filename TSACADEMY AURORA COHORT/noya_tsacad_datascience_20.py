# Basic mathematical operations


def main():
    print("welcome to noya's calculator")
    print("SELECT OPERATION")
    print(" + : addition")
    print(" - : subtraction")
    print(" * : multiplication")
    print(" / : division")
    print(' ')

    operation = input('enter the operation you want to perform ( + , - , * , / ): ') 
    value1 = float(input('enter your first number: '))
    value2 = float(input('enter your second number: '))

    result = None # result = None i.e pythone sets the result to none until it starts reading valid operations
    if operation == '+': # you can also use match operation:
        result = add_numbers(value1, value2)
    elif operation == '-':
        result = substract_numbers(value1, value2)
    elif operation == '*':
        resiult = multiply_numbers(value1, value2)
    elif operation == '/':
        result = divide_numbers(value1, value2)
    else:
        result = 'null operation'

    print(f"The result of {value1} {operation} {value2} is: {result}")

def add_numbers(a, b):
    return (a + b)

def substract_numbers(a, b):
    return (a - b)

def multiply_numbers(a, b):
    return (a * b)

def divide_numbers(a, b):
    return (a/b)

main()