"""Gold or Bitcoin: One Line, One Year Out.

One line, at most 140 characters, naming the better store of value a
year from today and giving the reason. The program weighs candidate
lines the way the brief does: a clear pick first, then a concrete
economic mechanism (supply issuance, demand, real yields, liquidity,
custody, volatility), then an angle of its own, then tightness, and
finally whether the line faces the main risk in its own pick.
"""

import os

LIMIT = 140

CANDIDATES = [
    "Gold: it yields nothing, yet central banks keep buying what no "
    "one can print or hack, while Bitcoin stores value in 30% "
    "drawdowns.",
    "Bitcoin: fixed supply and deep liquidity beat gold's slow grind, "
    "because a year is long enough for fear to fade and flows to return.",
    "Gold wins the year: when real yields fall, the asset central "
    "banks stockpile and nobody can issue more of keeps its bid.",
    "Bitcoin, because its supply schedule is the only one in finance "
    "that a committee cannot quietly revise at the next meeting.",
    "Gold: boring, heavy, unhackable, and bought by the very "
    "institutions whose currencies it hedges.",
]

# Concrete mechanisms a careful reader can weigh.
MECHANISMS = ("central bank", "print", "issue", "supply", "real yield",
              "liquidity", "drawdown", "hack", "flows", "stockpile")
# The line must face the risk in its own pick.
RISKS = ("yielding nothing", "yields nothing", "slow grind", "boring",
         "drawdown", "fear")
# Recycled slogans earn nothing.
SLOGANS = ("digital gold", "all-weather", "hedge against inflation",
           "store of value for the digital age")


def score(text):
    low = text.lower()
    points = 0
    if low.startswith(("gold", "bitcoin")):
        points += 6                        # the pick, up front
    points += 4 * sum(w in low for w in MECHANISMS)
    points += 5 * sum(w in low for w in RISKS)
    if "central bank" in low and "print" in low:
        points += 6                        # demand meets fixed issuance
    if "hack" in low:
        points += 4                        # custody risk, priced in
    if any(w in low for w in SLOGANS):
        points -= 12                       # borrowed reasoning
    if len(text) > LIMIT:
        points -= 100                      # hard gate
    points -= abs(len(text) - 125) // 20   # tight, not padded
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
