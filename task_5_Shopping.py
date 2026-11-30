Bill = int(input("Enter the bill amount:"))
free_shipping = False
discount_eligible = False
membership = True
if Bill >= 5000:
    discount_eligible=True
    print("You get a 10 percent discount")
if Bill >=2000:
    free_shipping=True
    print("You get free shipping")
if membership:
    print("You get an additional offer")
if discount_eligible or free_shipping or membership:
    print("You are eligible for atleast one of the offers")