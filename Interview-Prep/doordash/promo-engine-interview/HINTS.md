# Hints

Read one at a time and stop as soon as you're unstuck.

## Part 1

**1.1** Think about what the *pricing* code actually needs to know about a promotion. Can you describe every item-level promo in one or two shapes?

**1.2** There are really only two shapes:
- **Per-unit price:** `PercentOff` changes what one unit costs.
- **Group:** "g units cost c cents." `BundlePrice(apple, 3, $1.20)` means g=3, c=120. `BuyXGetYFree(milk, 1, 1)` means g=x+y=2, c=x × price.

If each promo class exposes `unit_cost()` and/or `group()`, the optimizer never needs to know which concrete class it's dealing with. Adding a fifth type then just means writing a new class.

**1.3** Validate in the constructor or in `add_promotion`: pct in (0, 100], qty ≥ 1, item exists in the catalog, no duplicate ids.

## Part 2

**2.1** Item-level promos only affect their own item, so you can optimize each item **independently**.

**2.2** For a single item, this is coin change / unbounded knapsack. Let `best[n]` = cheapest way to buy n units:
```
best[0] = 0
best[n] = min( best[n-1] + cheapest_single_unit_price,
               best[n-g] + c   for every group promo (g, c) with g <= n )
```
O(quantity × promos) per item. Keep a back-pointer per n so you can report which promos were used.

**2.3** Cart-level promos: after summing item costs, take the max `discount(subtotal)` across all cart promos. Clamp so the total doesn't go below 0.

**2.4** Money: store integer cents or `Decimal`. 10% off 50¢ is exactly 45¢, but 25% off $3.99 isn't a whole number of cents, so round only on the final receipt.

**2.5** Parsing pitfalls in `cart_3.txt`: `"  Apple   2  "` (case and whitespace), `apple` on two lines (merge them), `milk two`, `eggs 0`, `bread -1`, `cereal 1 extra`.

## Part 3

**3.1** Keep three layers separate:
- `HttpClient`: timeouts, retries, backoff. Knows nothing about promotions.
- Parser: JSON → `Promotion` objects, plus validation. Knows nothing about HTTP.
- `PromoEngine`: unchanged from Part 2. Doesn't know HTTP exists.

**3.2** Pagination loop:
```
page = 1
while page is not None:
    body = client.get_json(url(page))
    ...add promotions...
    page = body["next_page"]
```

**3.3** Retry loop: for attempt in 1..3, try the request. On 404, raise immediately (don't retry). On 429/5xx/timeout, sleep `Retry-After` or `base * 2**(attempt-1)` and try again. On the last attempt, re-raise.

**3.4** Testing without a server: pass the HTTP function (or a session object) and the `sleep` function into the client's constructor. In tests, pass fakes that return canned responses or raise errors, and a `sleep` that records delays instead of waiting. See `solution/test_solution.py`.

## What interviewers usually look for
- A clean `Promotion` abstraction, so adding a type doesn't touch the optimizer
- Spotting that greedy fails and using a DP
- Separating parsing, pricing, HTTP and formatting
- Handling bad input and network failures cleanly
- Talking through trade-offs out loud, and testing as you go
