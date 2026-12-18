# Workshop Booking Events (Stripe OA style)

> Source: [skillcopilotai.com — Stripe OA questions, Question 1](https://skillcopilotai.com/interview-questions/stripe-oa-questions#question-1-workshop-booking-events).
> This is a practice version of a Stripe OA problem, not a copy of the
> official one.

Read from stdin, write to stdout.

Build a processor for workshop reservations. Commands are handled in input
order. Every command starts with an **event ID**.

## Event IDs

The **first** time an event ID appears, it is used up, **even if the command
is ignored**. Any later command with the same event ID does nothing. Check
for a duplicate event ID before anything else.

## Commands

The first line is `q`. Exactly `q` commands follow, each in the form
`event_id COMMAND args...`:

| Command | Behavior |
|---|---|
| `CREATE workshop capacity` | Create a workshop. Ignore it if the workshop already exists. |
| `BOOK booking workshop` | Accept the booking only if the workshop exists, has a free place, and this booking ID has **never been accepted** before. |
| `CANCEL booking` | Cancel an active booking and free one place. Unknown or already-cancelled bookings do nothing. |
| `CAPACITY workshop capacity` | Change the capacity if the workshop exists and the new capacity is **at least** its active booking count. Otherwise ignore it. |

- A **cancelled** booking ID can never be reused.
- A **failed** `BOOK` does not reserve its booking ID, so a later event can try
  that booking again.

## Output

Print one `workshop capacity active_count` line per workshop, in **ASCII
lexicographic** workshop order. Print `EMPTY` if no workshop was created.

## Constraints

- At most 100,000 commands. Capacities are integers from 0 to 1,000,000,000.
- Command names and argument counts are always correct.
- An ID is 1 to 32 ASCII letters, digits, underscores, or hyphens. IDs are
  **case-sensitive**.
- Commands can still be invalid by the rules above, for example booking a
  workshop that doesn't exist.

## Sample

Input:
```
10
e1 CREATE art 2
e2 BOOK b1 art
e3 BOOK b2 art
e4 CAPACITY art 1
e5 CANCEL b1
e5 BOOK b3 art
e6 BOOK b3 art
e7 CANCEL b1
e8 BOOK b1 art
e9 CAPACITY art 3
```

Output:
```
art 3 2
```

- `e4` fails because two bookings are active.
- `e5 CANCEL b1` frees a place. The second `e5` is a duplicate, so it is
  discarded, and then `e6` books `b3`.
- `e7` does nothing because `b1` is already cancelled. `e8` fails because `b1`
  can't be booked again.
- The active bookings at the end are `b2` and `b3`.

## Suggested stages

1. `CREATE` and `BOOK`
2. Add `CANCEL`
3. Add `CAPACITY`
4. Add event-ID dedup, then rerun the earlier cases

## Things to think through before coding

- "Seen event IDs" and "accepted booking IDs" are two different facts. Why
  can't one set do both jobs?
- If you delete a booking when it is cancelled, how do you later reject an
  attempt to reuse its ID?
- If you mark a booking ID as used when the `BOOK` **fails**, what breaks?
- When does an event ID get marked as seen: before the command runs, or only
  if the command succeeds?

## Rules of the drill

Don't look at `solution.py` until `starter.py` passes its asserts. Aim for
40 to 60 minutes.
