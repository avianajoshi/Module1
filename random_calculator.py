import math
import random

lucky_number = random.randint(1,10)
print(f"The lucky number is: {lucky_number}")

fun_choices = ["Solve a riddle", "Play along with some jokes", "Play a trivia game", "DIY projects"]
random_activity = random.choice(fun_choices)
print(f"Your random activity is: {random_activity}")

print("\nGuess a number between 1 to 5.\n")
secret_number = random.randint(1,5)

while True:
    try:
        users_guess = int(input("Enter any number. "))

    except ValueError:
        print("Please add a valid number.")

    else:
        if users_guess == secret_number:
            print("Hooray you guessed the secret number!!!")
            break
        else:
            print("Sorry! You got the number wrong. Try again.")

decimal_number = float(input("Enter a decimal number. "))
print("The ceiling value of your number is:", math.ceil(decimal_number))
print("The floor value of your number is:", math.floor(decimal_number))

x = int(input("Enter positive number for x. "))
y = int(input("Enter a negetive number for y. "))

print("\nThe value of x after copying the sign from y is: ", math.copysign(x,y))

negetive_number = int(input("Enter a negetive number. "))
print("Absolute value is:", math.fabs(negetive_number))

num_1 = int(input("Enter a number for GCD. "))
num_2 = int(input("Enter the second number for GCD. "))

print(f"The GCD of {num_1} & {num_2}:", math.gcd(num_1, num_2))

print("\n===== FUN CALCULATOR SUMMARY =====\n")

print("Lucky number:", lucky_number)
print(f"Random activity: {random_activity}")
print("Secret number:", secret_number)