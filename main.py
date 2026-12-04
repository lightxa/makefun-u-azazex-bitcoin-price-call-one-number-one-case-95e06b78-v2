"""Bitcoin Price Call: One Number, One Case (variant 2).

Writes a single 280-character forecast to $OUTPUT_DIR/entry.txt:
one definite BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026,
plus the reasoning that produces that number and the level that would
invalidate the call.

The call is built from the market facts as of 4 Dec 2026, ~19:44 UTC:
BTC $49,157, down 4.9% in 24h, having broken below $50,000, below the
3 Dec low of $50,711, and below the $49,500 support. On 3 Dec BTC
crashed from a $58,900 open to a $51,956 close (-11.7%) on $2.64B of
liquidations, and the 30-day change is about -30%.

Variant 1 called a $53,400 rebound off the 3 Dec flush. That call is
stale: the flush did not hold, every level it leaned on has since
failed, so this variant takes the other side of the trade, the
continuation leg down, instead of repeating a rebound that the market
already rejected.
"""

import os

# Grounded market facts (4 Dec 2026, ~19:44 UTC, CoinGecko).
PRICE_NOW = 49_157
CHANGE_24H_PCT = -4.9
CHANGE_30D_PCT = -30
LOW_3_DEC = 50_711
SUPPORT_FAILED = 49_500
LIQUIDATIONS_3_DEC_B = 2.64

# The call: breakdown momentum from $49,157, after losing $50,000,
# $50,711 and $49,500 in succession, points to the next leg down.
# A further slide of roughly 5% by the target hour lands at $46,800.
TARGET_PRICE = 46_800

# Invalidation: a reclaim of the 3 Dec low turns the breakdown into a
# failed breakdown, so the call is dead if BTC gets back above it.
INVALIDATION_LEVEL = 50_711

ENTRY_TEXT = (
    "BTC/USD $46,800 at 21:00 WIB, 5 Dec 2026. "
    "BTC broke $50,000 and the 3 Dec low $50,711, then lost $49,500 "
    "support at $49,157, down 4.9% in 24h after a $2.64B liquidation "
    "flush. Another 5% slide from $49,157 lands at $46,800. "
    "Invalid if BTC reclaims $50,711."
)


def build_entry() -> str:
    """Return the forecast text, checking it against the gate first."""
    text = ENTRY_TEXT.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert f"${TARGET_PRICE:,}" in text, "entry must name the target price"
    assert "21:00 WIB" in text, "entry must name the target hour"
    assert f"${INVALIDATION_LEVEL:,}" in text, "entry must name the invalidation"
    return text


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    print(f"wrote {path} ({len(build_entry())} characters)")


if __name__ == "__main__":
    main()
