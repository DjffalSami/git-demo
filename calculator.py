def add(x, y):
    """Function to add two numbers"""
    return x + y

def subtract(x, y):
    """Function to subtract two numbers"""
    return x - y

def multiply(x, y):
    """Function to multiply two numbers"""
    return x * y

def divide(x, y):
    """Function to divide two numbers"""
    if y == 0:
        return "Error: Division by zero"
    return x / y

def power(x, y):
    """Function to raise x to the power of y"""
    return x ** y

def modulo(x, y):
    """Function to get the remainder of x divided by y"""
    if y == 0:
        return "Error: Modulo by zero"
    return x % y

def square_root(x):
    """Function to get the square root of a number"""
    if x < 0:
        return "Error: Cannot calculate square root of negative number"
    return x ** 0.5

def absolute(x):
    """Function to get the absolute value of a number"""
    return abs(x)