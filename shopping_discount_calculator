print("============================")
print("SHOPPING DISCOUNT CALCULATOR")
print("============================")

valid = False
while not valid:
  try:
    bill = float(input("Enter bill amount. "))
    discount_perc = float(input("Enter dicount percentage. "))
    people = int(input("Please enter the number of people. "))
    discount_amount = bill*discount_perc/100
    final_bill = bill - discount_amount
    person_pay = final_bill/people

  except ValueError: 
        print("Type numbers only.")
  except ZeroDivisionError:
        print("People cannot be 0.")

  else:
      print(f"Final bill: {final_bill}")
      print(f"Each person pays: {person_pay}")
      valid = True
  finally:
      print("Attemped finished.")