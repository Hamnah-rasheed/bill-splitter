
from decimal import Decimal

# E1
print("E1")
print(7 / 2)
print(7 // 2)
print(-7 // 2)
print(7 % 3)
print(divmod(17, 5))
print(2 ** 100)


# E2
print("\nE2")

bill = 100
people = 3
share = bill / people

for i in range(people):
    print(round(share, 2))

total = round(share, 2) * people
print("Total paid:", total)
print("Missing paisa:", round(bill - total, 2))


# E3
print("\nE3")

bill = Decimal("1000")
tax = bill * Decimal("16") / 100
bill_after_tax = bill + tax
tip = bill_after_tax * Decimal("10") / 100
final_bill = bill_after_tax + tip

print("Final bill:", final_bill.quantize(Decimal("0.01")))


# E4
print("\nE4")

print(Decimal(0.1))
print(Decimal("0.1"))
