# Record Validation and Joins (Stripe OA style)

> Source: [skillcopilotai.com — Stripe OA questions, Question 4](https://skillcopilotai.com/interview-questions/stripe-oa-questions#question-4-record-validation-and-joins).
> This is a practice version of a Stripe OA problem, not a copy of the
> official one.

Read from stdin, write to stdout.

Join account metadata to payment-style event records and total the amounts.

## Input

The first line is `m n`. Then come `m` metadata rows, then `n` event rows.

Each row is one physical line. Quoted fields can contain commas and doubled
quotes (`""`), but never line breaks.

## Metadata rows: `account,label`

A metadata row is valid only if:
- it parses as CSV with **exactly 2** fields,
- the account ID is 1 to 32 ASCII letters, digits, underscores, or hyphens
  (case-sensitive),
- the label is **not empty**.

The **last valid** row for an account wins. An invalid row never overwrites an
earlier valid one. Read **all** of the metadata before you process any events.

## Event rows: `event,account,amount`

An event row is valid only if:
- it parses as CSV with **exactly 3** fields,
- the event ID is 1 to 32 ASCII letters, digits, underscores, or hyphens
  (case-sensitive),
- the account exists in the **final** metadata,
- the amount is **1 to 9 ASCII digits**. Zero and leading zeros are fine.
  Signs, spaces, and decimal points are not. The amount is in cents.

The **first valid** row for an event ID wins, even if a later row with the
same ID names a different account. Invalid rows, including rows for unknown
accounts, do **not** use up the event ID.

Ignore malformed CSV and rows with the wrong number of fields. Don't trim
fields and don't change their case.

## Output

Print a CSV row `account,label,total_cents` for every valid account, in
**ASCII** account order. Include accounts with a total of 0. Quote a label in
the output when CSV requires it. Print `EMPTY` if there are no valid accounts.

## Constraints

- `m` and `n` are each at most 100,000.
- Each physical row is at most 256 characters.
- Totals can be larger than 32 bits.

## Sample

Input:
```
3 6
a,"North, Inc"
b,Beta
a,Alpha
e1,a,100
e1,b,900
e2,z,200
e2,b,40
e3,b,-5
e3,b,5
```

Output:
```
a,Alpha,100
b,Beta,45
```

- The final label for `a` is `Alpha`.
- The second `e1` can't move that event to `b`. The first `e1` already won.
- The first `e2` names the unknown account `z`, and the first `e3` has an
  invalid amount. Neither one uses up its event ID, so the later valid rows
  still count.

## Things to think through before coding

- What does `line.split(",")` do to `a,"North, Inc"`? Look at Python's `csv`
  module.
- `"٣".isdigit()` is `True` (that's an Arabic-Indic digit). Does that match
  "ASCII digits only"?
- At what point do you mark an event ID as seen? What goes wrong if you mark
  it before you know the row is valid?
- How does the output need to look for a label like `Say "hi"`?

## Rules of the drill

Don't look at `solution.py` until `starter.py` passes its asserts. Aim for
25 to 35 minutes.
