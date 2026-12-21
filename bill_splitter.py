
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction

PAISA = Decimal("0.01")


# TODO 1: Round money and calculate tip

def to_money(value):
    return Decimal(str(value)).quantize(
        PAISA, rounding=ROUND_HALF_UP
    )


def add_tip(bill, tip_percent):
    tip = Decimal(str(tip_percent)) / 100
    return to_money(bill * (1 + tip))


# TODO 2 and 3: Split bill equally

def split_equally(total, people):
    if people <= 0:
        raise ValueError("People must be greater than zero")

    total = to_money(total)
    paisa = int(total * 100)

    share, leftover = divmod(paisa, people)

    shares = []

    for i in range(people):
        amount = share

        if i < leftover:
            amount += 1

        shares.append(Decimal(amount) / 100)

    assert sum(shares) == total

    return shares


# TODO 4 and 5: Split bill using fractions

def split_by_fractions(total, fractions):
    total = to_money(total)

    parts = [Fraction(f) for f in fractions]

    if sum(parts) != 1:
        raise ValueError("Parts must add up to 1")

    shares = []

    for p in parts:
        amount = total * Decimal(p.numerator) / Decimal(p.denominator)
        shares.append(to_money(amount))

    shares[-1] += total - sum(shares)

    assert sum(shares) == total

    return shares


# Testing

if __name__ == "__main__":

    print("Money:", to_money("25.678"))

    print("Bill with tip:", add_tip(Decimal("1000"), "10"))

    print("Equal split:", split_equally(Decimal("100"), 3))

    print("Fraction split:",
          split_by_fractions(Decimal("1100"), ["1/2", "1/3", "1/6"]))

    print("Another split:",
          split_by_fractions(Decimal("100"), ["1/2", "1/4", "1/4"]))

    try:
        print(split_by_fractions(Decimal("100"), ["1/2", "1/4", "1/3"]))
    except ValueError as e:
        print("Error:", e)
