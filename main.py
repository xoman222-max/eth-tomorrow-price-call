"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for tomorrow (Dec 6 close) to /output/entry.txt.

Thesis (flush-base retrace): Friday Dec 4 saw a 19% liquidation flush -
ETH fell from a $1,622 high to a $1,313 wick, its lowest since Jan 2023,
as $2.29B of positions were forced out in a single hour, 89% of them longs.
A flush that violent leaves a mechanical bounce target: the 38.2%
retracement of the flush range. The bounce stalls there because $1,500 -
the level ETH lost on Friday - now sits overhead as supply. The call is
wrong if a 4h candle closes below $1,281, today's second-leg low.

The price is computed from the named levels, not typed in as a literal,
so the arithmetic in the text can be re-derived from this file alone.
No network, no randomness: two runs produce byte-identical output.
"""

import os

# Named levels, verified Dec 5 2026 ~16:15 UTC (CoinGecko + Coinbase/CoinGlass
# coverage): Friday high, overnight wick low, today's second-leg low.
FLUSH_HIGH = 1622        # Friday Dec 4 high, USD
FLUSH_LOW = 1313         # Friday overnight wick low, lowest since Jan 2023
RETRACE = 0.382          # first Fibonacci retracement of the flush range
SUPPLY_CAP = 1500        # the level ETH lost on Friday, now overhead supply
INVALIDATION = 1281      # Dec 5 second-leg low (CoinGecko hourly low)
# Invalidation uses a 4h close, not a wick: a brief dip under $1,281 that
# recovers inside the candle does not kill the thesis; a close under it does.
TARGET_DATE = "Dec 6"    # tomorrow: the day after entries close

OUTPUT_PATH = "/output/entry.txt"


def target_price() -> int:
    """38.2% retracement of the $1,622-$1,313 flush range, whole dollars."""
    return round(FLUSH_LOW + RETRACE * (FLUSH_HIGH - FLUSH_LOW))


def build_entry() -> str:
    price = target_price()
    return (
        f"ETH closes {TARGET_DATE} at ${price:,}. "
        f"Friday's 19% flush - ${FLUSH_HIGH:,} to a ${FLUSH_LOW:,} wick, "
        f"lowest since Jan 2023 - was a liquidation cascade: "
        f"$2.29B in one hour, 89% longs. "
        f"The flush-base retrace targets 38.2% of the "
        f"${FLUSH_HIGH:,}-${FLUSH_LOW:,} range: ${price:,}, "
        f"capped under ${SUPPLY_CAP:,} supply. "
        f"Wrong on a 4h close below ${INVALIDATION:,}."
    )


def main() -> None:
    text = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
