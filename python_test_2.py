def add(a,b):
    return a+b

def subtract(a,b):
        return a-b

def multiply(a,b):
      return a*b

def divide(a,b):
      return a/b


try:
    print("\n==== Function Calculator ====\n")
    a = int(input("Enter a number. "))
    b = int(input("Enter the second number. "))
    operation = input("Choose an operation from: Add, Subtract, Multiply, Divide. ")

    if operation == "Add" or operation == "add":
      print("Your answer is:", add(a,b))
    elif operation == "Subtract" or operation == "subtract":
      print("Your answer is:", subtract(a,b))
    elif operation == "Multiply" or operation == "multiply":
      print("Your answer is:", multiply(a,b))
    elif operation == "Divide" or operation == "divide":
      print("Your answer is", divide(a,b)) 
    else:
      print("Unknown operator.")

except ValueError:
    print("Enter only numbers.")
except ZeroDivisionError:
    print("We can't divide by 0.")

finally:
    print("Thank you for using the calculator!!!")
      