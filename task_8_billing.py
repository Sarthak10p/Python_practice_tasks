Bill=float(input("Enter the amount"))
if Bill>1000:
    Discounted_amount=Bill-0.1*Bill
    after_VAT=Discounted_amount+0.13*Discounted_amount
else:
    after_VAT=Bill+0.13*Bill
print(f"Money to be paid in total = {after_VAT}")
split=after_VAT/3
print(f"Each friend should pay {split}")

order = ["MoMo","Pizza","Coke"]
if "Coke" in order:
    print("The customer ordered coke")
else:
    print("coke was not Ordered")

Customer_Money=float(input("Enter your total budget"))
if Customer_Money >= after_VAT:
    print("Customer have enough money to pay the bill")
else:
    print("Not enough money")

Total_money=1001
Number_of_friends=3
splited_money=Total_money/Number_of_friends
print(f"Each friend get {splited_money}")