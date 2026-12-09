# SOL Tomorrow: The Sharpest One-Line Call — candidates & internal tournament

Context (9 Dec 2026 ~15:16 UTC): SOL ≈ $62.48, +6.0% today, open $58.92,
high $63.27, low $58.58, prev close $58.93; still −12% on the week (down from ~$72).
Judge brief applied verbatim: exact SOL/USD price for tomorrow + single catalyst,
concrete mechanism (who buys/sells, why, how it shows in price by tomorrow),
conviction with no hedging, one clean English sentence, non-obvious angle.
Every candidate carries the word "tomorrow", an exact price with cents, and one catalyst.

## Candidates

1. **Short-stop squeeze (long)** — "SOL closes tomorrow at $66.40 as perp shorts stacked above today's $63.27 high are forced to buy back through $64, turning stops into demand."
2. **Spot ETF chase (long)** — "SOL hits $65.85 tomorrow as spot ETF desks chase today's 6% jump rather than close the day underweight into the year-end rebalance."
3. **Late-long liquidation fade (short)** — "SOL fades to $58.70 tomorrow as late perp longs who chased the $63.27 high get liquidated once spot bids step back below $61."
4. **Validator unstake selling (short)** — "SOL slips to $59.20 tomorrow as validators who unstaked after the slide from $72 sell their first liquid tranche into thin books."
5. **Dealer delta hedge (long)** — "SOL pins $64.50 tomorrow as dealers who sold $65 calls buy spot to hedge delta every time price pushes through $63.50."
6. **Memecoin gas refill (long)** — "SOL prints $65.30 tomorrow as memecoin snipers refill gas wallets after today's volume spike drains the SOL they burned chasing launches."
7. **BTC profit rotation (long)** — "SOL reaches $67.10 tomorrow as BTC traders rotate profits into the only major still down 12% on the week, forcing offers higher."

## Tournament (pairwise, judge brief verbatim; A/B positions swapped on key pairs)

Quarter duels:
- 1 vs 2 → **1 wins**: both complete calls, but 1 names forced buyers (shorts
  buying back through a level) while 2's ETF desks merely "chase" — mechanism
  criterion 2 decides it. Swapped order (2 as A, 1 as B): 1 wins again.
- 3 vs 4 → **3 wins**: liquidation of identifiable late longs below a stated
  trigger beats a diffuse unstake tranche with no forced timing for tomorrow.
- 5 vs 6 → **5 wins**: dealer delta hedging is a real, price-contingent buy
  flow; gas refills are too small to move SOL to a stated level.
- 7 gets a bye as the only rotation angle.

Semifinals:
- 1 vs 3 → **1 wins**: same perp-positioning family, opposite directions.
  After a +6% day that held near its high, stacked short stops above $63.27
  are the nearer forced flow; 3 needs spot bids to vanish first, an extra
  assumption. Swapped order: 1 wins again.
- 5 vs 7 → **5 wins**: 7's "forcing offers higher" is hand-waving and $67.10
  is the least credible level; 5's hedge flow is mechanical and level-bound.

Final:
- 1 (A) vs 5 (B) → **1 wins**: 5 is clever but "pins" reads as no direction
  (criterion 3, conviction) and $64.50 is barely above today's high, a timid
  call. 1 commits to a direction and a level with forced buyers behind it.
- Swapped, 5 (A) vs 1 (B) → **1 wins again**: criterion 1 (crisp exact call +
  single catalyst at a glance) and criterion 3 both favour 1; 5 only takes
  criterion 5 (unusual angle), which is weighted last.

## Winner

Candidate 1, shipped in main.py. Revision after re-reading the judge brief
(criteria 2+3+4: mechanism, conviction, sharp word choice): "stacked / are
forced / into demand" became "trapped / must buy back / into the bid" — the
forced buyers and exactly how their flow shows up in price are now
unmistakable at a glance. Final shipped sentence:

"SOL closes tomorrow at $66.40 as perp shorts trapped above today's $63.27 high must buy back through $64, turning their stops into the bid."
