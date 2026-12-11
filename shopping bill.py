print("===== SHOPPING BILL =====")

p1 = float(input("Enter product 1 price: "))
p2 = float(input("Enter product 2 price: "))
p3 = float(input("Enter product 3 price: "))

total = p1 + p2 + p3

discount = total * 10 / 100

final_bill = total - discount

print("\n===== BILL SUMMARY =====")
print("Total:", total)
print("Discount:", discount)
print("Final Bill:", final_bill)
print("You Saved:", discount)