user_totalbill=float(input("Enter the total bill amount: "))
tip_percentage=15
split_bill=3
tip_amount=float(tip_percentage/100)*user_totalbill
total_bill_with_tip=user_totalbill+tip_amount
print("tip amount:",tip_amount)
print("total bill with tip:",total_bill_with_tip)
