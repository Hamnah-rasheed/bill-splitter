# bill-splitter

OSSD (CS356) Lab 2: a restaurant bill splitter that is exact to the paisa.

Run with `python bill_splitter.py`, `python memory_explorer.py` or `python exercises.py`.
Predictions are written as comments in `memory_explorer.py`.

## Exercise answers

**E1**

| Expression | Result | Reason |
| --- | --- | --- |
| `7 / 2` | `3.5` | True division gives a float |
| `7 // 2` | `3` | Floor division rounds down |
| `-7 // 2` | `-4` | Rounds down, towards minus infinity |
| `7 % 3` | `1` | Remainder |
| `divmod(17, 5)` | `(3, 2)` | Quotient and remainder |
| `2 ** 100` | `1267650600228229401496703205376` | Python ints do not overflow |

**E2:** `round(100 / 3, 2)` is `33.33`. Three shares make `99.99`, so Rs 0.01 (1 paisa) is missing.

**E3:** Rs 1000 plus 16% sales tax is Rs 1160.00. A 10% tip on that gives Rs 1276.00.

**E4:** `0.1` is a binary float that cannot store one tenth exactly. `Decimal(0.1)` copies that
stored value with all its error, printing `0.1000000000000000055511151231257827021181583404541015625`.
`Decimal("0.1")` reads the text digits, so it is exactly `0.1`.
