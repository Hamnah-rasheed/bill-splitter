"""Lab 2 exercises E1 to E4."""
from decimal import Decimal

from bill_splitter import add_tip, to_money

print("E1")
print("7 / 2        =", 7 / 2)
print("7 // 2       =", 7 // 2)
print("-7 // 2      =", -7 // 2)
print("7 % 3        =", 7 % 3)
print("divmod(17,5) =", divmod(17, 5))
print("2 ** 100     =", 2 ** 100)

print("\nE2")
share = round(100 / 3, 2)
paid = share * 3
print(f"Each pays {share}, together {paid:.2f}, missing {100 - paid:.2f}")

print("\nE3")
taxed = to_money(Decimal("1000") * Decimal("1.16"))
print("Tax then 10% tip: Rs", add_tip(taxed, "10"))

print("\nE4")
print(Decimal(0.1))
print(Decimal("0.1"))
