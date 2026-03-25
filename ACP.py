bill_houshold_items=int(input("What is the total cost of the household items that you have bought? "))
payment_choice=input("Would you like to pay the exact price or would you like some change?").lower()
if payment_choice=="exact price":
    print("The price you have to pay is",bill_houshold_items,"dirhams.")
    print("Thank you.")
else:
    extra_money=int(input("How much money will you pay to recive change?"))
    change=(extra_money-bill_houshold_items)
    print("Your change is",change,".")
    print("Thank you.")
    