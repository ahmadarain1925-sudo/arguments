bill_amount=float(input("enter the bill amount:"))
percentage=float(input("enter the tip percentage:"))
def calculate_bill(bill_amount,tip_percentage):
    tip_amount=bill_amount*(tip_percentage/100)
    total_bill=bill_amount+tip_amount
    return total_bill
total_bill=calculate_bill(bill_amount,percentage)
print("the total bill is:",total_bill)