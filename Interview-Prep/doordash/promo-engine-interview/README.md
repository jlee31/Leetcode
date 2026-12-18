# Grocery Promo Engine: Practice Interview Question

**Time:** about 60–75 minutes · **Language:** any (the starter code and reference solution are in Python 3, standard library only)

You're building the pricing service for a grocery delivery app. Stores run promotions, and when a customer checks out, the app should apply the **combination of promotions that gives the lowest price**.

Work through the parts in order. Don't open `solution/` or `HINTS.md` until you've given it a real try.

```
README.md            <- you are here
HINTS.md             <- spoilers, ordered from small nudge to full approach
expected_output.txt  <- what your program should print for all 3 carts
data/
  catalog.txt        <- item prices
  promotions.json    <- the Part 1/2 promotions as JSON (optional shortcut)
  carts/             <- cart_1.txt, cart_2.txt, cart_3.txt (cart_3 = edge cases)
api/                 <- the JSON pages the mock server returns
mock_server.py       <- local fake promotions service for Part 3
starter/             <- empty skeleton to fill in
solution/            <- reference solution + tests
```

---

## Part 1: The promotion store (about 15 min)

Design a `PromoEngine` class that holds a price catalog and a set of promotions.

```python
engine = PromoEngine(catalog)            # catalog: {"apple": 0.50, "milk": 3.99, ...}
promo_id = engine.add_promotion(promo)   # returns a unique id
engine.remove_promotion(promo_id)
engine.list_promotions()
```

Support these four promotion types. Model them however you like, but expect to be asked how you'd add a fifth.

| Type | Example | Meaning |
|---|---|---|
| `PercentOff(item, pct)` | `PercentOff("cereal", 25)` | 25% off every unit of that item |
| `BuyXGetYFree(item, x, y)` | `BuyXGetYFree("milk", 1, 1)` | For every x bought, the next y are free |
| `BundlePrice(item, qty, price)` | `BundlePrice("apple", 3, 1.20)` | Any 3 apples cost $1.20 together |
| `CartThreshold(min_spend, amount_off)` | `CartThreshold(20.00, 3.00)` | $3 off if the subtotal is at least $20 |

---

## Part 2: Pricing carts from files (about 25 min)

Write `price_cart(path)`. It reads one cart file and returns a receipt with the **original subtotal, final total, savings, and which promotions were applied**. Run it over every file in `data/carts/`.

### Rules
1. Each unit of an item can be covered by **at most one** item-level promotion. Different units of the same item **can** use different promotions.
2. Item-level promotions are applied first. `CartThreshold` is then checked against the **discounted** subtotal. Only the single best cart-level promotion applies, and the total can't go below $0.
3. Avoid floating-point errors with money, and round to cents only at the end.
4. Cart files have one `item quantity` pair per line, and parsing should be forgiving:
   - Skip blank lines and lines starting with `#`.
   - Item names aren't case-sensitive, and extra whitespace is fine.
   - If an item appears on more than one line, add the quantities together.
   - Skip anything else with a warning instead of crashing: unknown items, non-numeric or non-positive quantities, and lines with the wrong number of fields.

### Data

`data/catalog.txt`
```
apple 0.50
banana 0.25
milk 3.99
eggs 4.50
bread 2.75
cereal 5.00
```

Active promotions (also in `data/promotions.json`):
```
P1: BundlePrice("apple", 3, 1.20)
P2: PercentOff("apple", 10)
P3: BuyXGetYFree("milk", 1, 1)
P4: PercentOff("cereal", 25)
P5: CartThreshold(20.00, 3.00)
```

`data/carts/cart_1.txt`
```
apple 7
milk 3
bread 1
cereal 2
```

### Expected output for cart_1 (see `expected_output.txt` for all three carts)
```
cart_1.txt
  apple  x7   -> $2.85   (P1 x2, P2 x1)
  milk   x3   -> $7.98   (P3 x1)
  bread  x1   -> $2.75
  cereal x2   -> $7.50   (P4 x2)
  Subtotal: $28.22   After items: $21.08   Cart promo: -$3.00 (P5)
  TOTAL: $18.08   You saved $10.14
```

Your formatting doesn't need to match exactly, but your numbers should.

> **The trap:** 10% off all 7 apples costs $3.15. But two 3-for-$1.20 bundles plus one apple at 10% off costs $2.40 + $0.45 = **$2.85**. A greedy "pick the best single promo" approach gets this wrong.

---

## Part 3: Load promotions over HTTP (about 15–20 min)

Promotions no longer come from code. A promotions service owns them, and you need to load them into your engine before pricing carts.

```
GET http://localhost:8000/v1/stores/{store_id}/promotions?page={n}
```

Start the local fake service in a second terminal:
```bash
python3 mock_server.py            # well-behaved
python3 mock_server.py --flaky    # first request for each page fails with 503 or 429
python3 mock_server.py --slow     # page 2 takes 5 seconds (test your timeout)
```
Only `store_42` exists. Any other store returns `404`.

### Sample response (page 1 of 2, see `api/` for both)
```json
{
  "store_id": "store_42",
  "page": 1,
  "next_page": 2,
  "promotions": [
    {"id": "P1", "type": "BUNDLE_PRICE", "item": "apple", "qty": 3, "price_cents": 120},
    {"id": "P2", "type": "PERCENT_OFF", "item": "apple", "pct": 10},
    {"id": "P3", "type": "BUY_X_GET_Y", "item": "milk", "x": 1, "y": 1}
  ]
}
```

### Requirements
1. Write `load_promotions(store_id)`. It follows `next_page` until it's `null` and adds each promotion to the engine.
2. Log and skip **unknown types** (page 2 has a `FREE_DELIVERY`).
3. Reject **malformed entries** with a clear error and still load the rest. Page 2 has one with `pct: 150` and one with a missing field.
4. **Failures:**
   - `429` / `503`: retry with exponential backoff, up to 3 attempts. Honour `Retry-After` if it's present.
   - `404`: raise a clear "store not found" error.
   - Set a timeout (for example, 2 s) and treat hitting it as a retryable failure.
5. Prices from the API are in **cents**. Your Part 2 output must be **identical** whether promotions come from code or HTTP.
6. **Testing:** Be ready to explain how you'd test this without a real server. Write at least one test for pagination and one for retry-then-succeed.

---

## Follow-ups (whatever time is left)

Pick one or two. These are discussion questions, so there's no reference code for them.

- **Multiple stores:** Each store has its own catalog and promotions. For each cart, which store is cheapest?
- **Coupon limit:** A customer can use at most **K** promotions across the whole cart. Find the best total.
- **Expiry:** Promotions have start and end dates, and carts have a checkout timestamp.
- **Stacking:** Some promotions are `stackable`, such as 10% off applied *on top of* a bundle price. How does your model change?
- **Caching:** Promotions change about once an hour, but you price thousands of carts a minute. Where do you cache, and how do you invalidate?
- **Concurrency:** You need promotions for 200 stores at startup. Fetch them in parallel without getting rate limited.
- **Consistency:** A promotion is removed halfway through pricing a batch. Should carts before and after the change get different results?
- **Flip it around:** Expose the engine as `POST /carts/price` (body: list of `{item, qty}`, response: receipt). What status codes do you return for an unknown item or an empty cart?
- **Scale:** There are 10 million cart files and 50k promotions. What changes?

---

## Checking your work
```bash
python3 starter/promo_engine.py                 # your code
diff <(python3 starter/promo_engine.py) expected_output.txt

python3 solution/reference.py                   # reference, local promos
python3 solution/reference.py --api             # reference, via mock_server.py
python3 -m unittest discover -s solution        # reference tests
```
