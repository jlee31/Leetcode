# Monthly Charges (Stripe OA, Parts 1-4)

Write `calculate_monthly_charges(subscriptions, changes, products, usages)` in
Python 3. All four parameters are lists of strings. Return a 2D list of
strings.

> Rebuilt from photos of the screen. Wording marked **[reconstructed]** was
> not fully visible.

## General Constraints and Assumptions

- All inputs are well-formed and valid.
- All money amounts are in USD cents (`1000` = $10.00).
- A billing cycle is exactly 30 days.
- Subscription IDs are unique across all subscriptions.
- A user may have several active subscriptions at once.
- A user may have usage charges with no subscriptions.
- Final charges are **floored to the nearest cent right before charging** the
  customer. If a customer owes $10.66666 for sub_1 and $20.66666 for sub_2,
  the charge is `floor(1066.666 + 2066.666) = 3133`. Sum first, floor once.
- Changes may not be given in chronological order.
- Each inner list of the output holds a user ID and that user's total charge
  as a string, for example `["user_1", "3500"]`.

---

## Part 1: Monthly Charges from Subscriptions

Each subscription is `user_id,subscription_id,monthly_cost`. A user's total is
the sum of `monthly_cost` over all of their active subscriptions.

```python
subscriptions = [
    "user_1,sub_a,1000",
    "user_1,sub_b,2500",
    "user_2,sub_c,500",
    "user_2,sub_d,3000",
    "user_2,sub_e,1500",
    "user_3,sub_f,2000",
]
# -> [["user_1", "3500"], ["user_2", "5000"], ["user_3", "2000"]]
```

---

## Part 2: Mid-Month Subscription Changes

Customers do not always keep the same subscriptions for a whole cycle. They
may upgrade, downgrade, or add subscriptions partway through. **[reconstructed]**

The cycle runs from day 1 through day 30. All initial subscriptions start on
day 1. Charges are prorated:

```
charge = monthly_cost * (days_active / 30)
```

A change with `change_day = t` retires the old subscription **at the start of
day t**, so `days_active = change_day - start_day`. The new subscription starts
on day `t`. A subscription that is still active at the end of the cycle has
`days_active = 31 - start_day`.

Each change is `user_id,old_subscription_id,new_subscription_id,new_monthly_cost,change_day`.

```python
subscriptions = [
    "user_1,sub_a,1000",
    "user_1,sub_b,2500",
    "user_2,sub_c,500",
    "user_3,sub_d,2000",
]
changes = [
    "user_1,sub_a,sub_a_plus,1500,11",
    "user_1,sub_a_plus,sub_a_pro,3000,21",
    "user_2,sub_c,sub_c_premium,1200,16",
]
# -> [["user_1", "4333"], ["user_2", "850"], ["user_3", "2000"]]
```

```
user_1: sub_a      1000 * 10/30 =  333.33
        sub_a_plus 1500 * 10/30 =  500
        sub_a_pro  3000 * 10/30 = 1000
        sub_b      2500 * 30/30 = 2500
        total 4333.33 -> 4333
user_2: sub_c 500 * 15/30 = 250, sub_c_premium 1200 * 15/30 = 600 -> 850
```

---

## Part 3: Usage-Based Billing

Users are also charged for usage. **[reconstructed]**

- `products` lines are `product_id,cost_per_unit` (cents per unit).
- `usages` lines are `user_id,product_id,amount`.
- A user's usage charge is the sum of `amount * cost_per_unit` over all of
  their usage lines. Usage is **not** prorated.
- Total = prorated subscription charges + usage charges, floored once at the
  end.

```python
subscriptions = ["user_1,sub_a,1000", "user_2,sub_b,2000"]
changes = ["user_1,sub_a,sub_a_plus,1500,16"]
products = ["api_calls,2", "storage_gb,50"]
usages = [
    "user_1,api_calls,5000",
    "user_1,api_calls,3000",
    "user_1,storage_gb,12",
    "user_2,api_calls,2000",
    "user_2,storage_gb,8",
]
# -> [["user_1", "17850"], ["user_2", "6400"]]
```

```
user_1: sub_a 500 + sub_a_plus 750 + api (8000 * 2) 16000 + storage (12 * 50) 600 = 17850
user_2: sub_b 2000 + api 4000 + storage 400 = 6400
```

---

## Part 4: Tiered Usage Billing

Usage is now billed with tiered (graduated) pricing. **[reconstructed]**

Each `products` line is now `product_id,tier_upper_bound,cost_per_unit`. Tiers
are listed from lowest to highest. The last tier of each product has `inf` as
its upper bound. A product with a single `inf` tier works like the flat
pricing in Part 3.

A user's **total** usage of a product is split across the tiers. Units up to
the first bound use the first price. Units from there up to the second bound
use the second price, and so on.

```python
subscriptions = ["user_1,sub_a,2000", "user_2,sub_b,1000"]
changes = []
products = [
    "api_calls,1000,5",
    "api_calls,5000,3",
    "api_calls,inf,1",
    "storage_gb,10,100",
    "storage_gb,inf,75",
]
usages = [
    "user_1,api_calls,7000",
    "user_1,storage_gb,25",
    "user_2,api_calls,800",
]
# -> [["user_1", "23125"], ["user_2", "5000"]]
```

```
user_1: sub_a 2000
        api_calls 7000: 1000*5 + 4000*3 + 2000*1 = 19000
        storage_gb 25:  10*100 + 15*75         =  2125
        total 23125
user_2: sub_b 1000 + api_calls 800*5 = 4000 -> 5000
```

---

## Assumptions this drill makes (NOT confirmed from the original)

1. **Output order:** sorted by `user_id` as plain strings. All the examples
   match that, and they also match first-appearance order. If the real tests
   had `user_10`, the two would differ.
2. **Users with only usage** still show up in the output.
3. **Tiered usage is summed per product before tiering.** Two lines of 600
   `api_calls` are priced as 1200 units, not as two separate 600s.
4. **Part 3 and Part 4 product formats:** the final submission must handle
   the Part 4 format. Handling both (2 fields means flat, 3 fields means
   tiered) is a nice touch.

## Things to think through before coding

- Changes come **out of order** and can **chain** (`sub_a -> sub_a_plus ->
  sub_a_pro`). How do you know `sub_a_plus`'s start day when you process its
  retirement?
- Floating-point: `1000 * (10/30)` summed three times is not exactly `1000.0`.
  Can you keep everything an integer until the single floor at the end?
- What happens if you floor each subscription separately? Check the
  user_1 numbers in Part 2.
- Tiers: what is "units in this tier" when the previous bound is `1000`, this
  bound is `5000`, and the user has 7000 units? And when they have 800?

## Rules of the drill

Don't look at `solution.py` until `starter.py` passes its asserts. Time
yourself: aim for Parts 1-4 in about 60 minutes.
