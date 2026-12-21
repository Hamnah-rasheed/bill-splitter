"""Lab 2, Part B: split a restaurant bill exactly."""
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

PAISA = Decimal("0.01")


def to_money(value):
    """Round a value to 2 decimal places, halves going up."""
    return Decimal(value).quantize(PAISA, rounding=ROUND_HALF_UP)


# TODO 1: add the tip
def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))


# TODO 2 and 3: split equally in whole paisa
def split_equally(total, people):
    if people < 1:
        raise ValueError("There must be at least 1 person")
    paisa = int(total * 100)
    each, leftover = divmod(paisa, people)
    shares = []
    for i in range(people):
        extra = 1 if i < leftover else 0
        shares.append(to_money(Decimal(each + extra) / 100))
    return shares


# TODO 4 and 5: uneven split with Fraction
def split_by_fractions(total, fractions):
    parts = [Fraction(f) for f in fractions]
    if sum(parts) != 1:
        raise ValueError("Parts must add up to 1")
    shares = [to_money(total * p.numerator / p.denominator) for p in parts]
    shares[-1] += total - sum(shares)  # last person absorbs rounding
    return shares


def main():
    print("0.1 + 0.2 =", 0.1 + 0.2)
    print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
    print()

    bill = to_money(input("Bill amount (Rs): "))
    tip_percent = input("Tip percent (e.g. 10): ")
    people = int(input("How many friends? "))

    total = add_tip(bill, tip_percent)
    print(f"\nTotal with tip: Rs {total}")
    shares = split_equally(total, people)
    for number, share in enumerate(shares, start=1):
        print(f"  Friend {number} pays Rs {share}")
    print(f"Check: shares add up to Rs {sum(shares)}")

    print("\nUneven split example (1/2, 1/3, 1/6):")
    fractions = ["1/2", "1/3", "1/6"]
    for part, share in zip(fractions, split_by_fractions(total, fractions)):
        print(f"   {part} -> Rs {share}")


if __name__ == "__main__":
    main()
