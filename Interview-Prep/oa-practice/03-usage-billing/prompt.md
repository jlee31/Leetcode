# Usage Billing (Stripe OA style)

> Source: [skillcopilotai.com — Stripe OA questions, Question 2](https://skillcopilotai.com/interview-questions/stripe-oa-questions#question-2-usage-billing).
> This is a practice version of a Stripe OA problem, not a copy of the
> official one.

Read from stdin, write to stdout.

Each input record has an account ID and a nonnegative number of usage units.
**Combine all records for an account** before you apply its monthly allowance
or credit.

## Input

The first line is `n allowance credit`. The next `n` lines are `account units`.

Every account gets the same `allowance` (in units) and the same `credit` (in
cents). Each one applies **once per account for the whole batch**.

## Calculation (per account)

1. `billable = max(0, total_units - allowance)`
2. Price `billable` in progressive bands. These are **not** one rate applied
   to the whole total:
   - the first 100 units cost 5 cents each
   - the next 900 units cost 3 cents each
   - every unit after that costs 1 cent
3. `charge = max(0, band_charge - credit)`

## Output

Print one `account charge_in_cents` line per account, sorted in **ASCII
lexicographic** account order. Include accounts with zero usage or zero
charge. If `n` is 0, print `EMPTY`.

## Constraints

- At most 100,000 records.
- Units, allowance, and credit are integers from 0 to 1,000,000,000.
- An account ID is 1 to 32 characters long. It may use ASCII letters, digits,
  underscores, and hyphens, and it is **case-sensitive**.
- Every row is valid.
- Use a wide integer type. No rounding or floating point is needed.

## Sample

Input:
```
5 50 100
a 100
a 100
b 50
c 1150
c 0
```

Output:
```
a 550
b 0
c 3200
```

- `a`: 200 total units, so 150 are billable. `100*5 + 50*3 - 100 = 550`.
- `b`: 50 total units, so 0 are billable. The charge is 0, but `b` is still
  printed.
- `c`: 1150 total units, so 1100 are billable.
  `100*5 + 900*3 + 100*1 - 100 = 3200`.

## Things to think through before coding

- Try an account with two 100-unit records. What goes wrong if you subtract
  the allowance from each record instead of from the total?
- Where does each band start and end? Check exactly 100, 101, 1000, and 1001
  billable units.
- What does ASCII order do with `B`, `a`, `_`, `-`, and `9`? Python's default
  string sort is ASCII order. Does `sort(key=str.lower)` match it?
- With `n = 0` there are no record lines, and the input might not end in a
  newline. Does your parser still work?
- In C++, what is the biggest charge possible here? Does it fit in an `int`?

## Rules of the drill

Don't look at `solution.py` until `starter.py` passes its asserts. Aim for
about 25 minutes.
