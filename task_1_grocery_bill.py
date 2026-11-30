noodles_price = 25
number_of_noodles = 3
juice_price = 80
Number_of_bottles = 2
biscuit_price = 120
number_of_biscuits = 1
Total_price_of_noodles=(noodles_price * number_of_noodles)
Total_price_of_juice=(juice_price * Number_of_bottles)
Total_price_of_biscuits=(biscuit_price * number_of_biscuits)
Grand_Total=(Total_price_of_noodles+Total_price_of_biscuits+Total_price_of_juice)
print("Grand_Total = ", Grand_Total)
Customer_Money=500
Remaning_Money=Customer_Money - Grand_Total
if (Customer_Money >= Grand_Total):
    print("Customer have enough money to pay the bill")
    print(f"Remaning_Money = {Remaning_Money}")
else:
    print(f"Customer is {Remaning_Money }short to the bill")