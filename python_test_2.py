def add(a,b):
    return a+b

def subtract(a,b):
        return a-b

def multiply(a,b):
      return a*b

def devide(a,b):
      return a/b


try:
    num_1 = int(input("Enter a number."))
    num_2 = int(input("Enter the second number."))
    add()
    subtract()
    multiply()
    devide()
except ValueError:
      print("Enter a valid number.")
      