"""Bitcoin Closing Price on 7 December.

Writes one exact Bitcoin price call for the Binance BTC/USDT daily close
on 7 December 2026, plus one sentence of concrete reasoning, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call: $44,700.

Why that number, from live market data checked during the build
(~20:19 UTC 5 Dec 2026):
- Bitcoin crashed to a $41,541 low on 5 Dec, its lowest since January
  2024, after a $3.7-3.9B liquidation cascade (about 86% longs) and two
  straight days of spot ETF outflows ($715.6M on 4 Dec, $535.7M on
  5 Dec, about $1.25B combined).
- The bounce off that low reached roughly $44,500-44,600, but the
  session high of $45,937.50 is the first hurdle and $46,000 is the
  resistance traders are watching.
- The call is a stall, not a reversal: the forced sellers are flushed,
  but the ETF outflow flow has not turned, so buyers cannot reclaim
  $46,000 and the close lands just under the bounce, at $44,700.

The entry holds exactly two things: one exact price in USD, and one
sentence of reasoning naming the levels and the flow behind it.
"""

import os

ENTRY = (
    "$44,700. The bounce off the $41,541 capitulation low stalls under "
    "the $45,937 session high while two straight days of $1.25 billion "
    "in spot ETF outflows keep buyers from reclaiming $46,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back what was written: the sealed gate scorer refuses any
    # entry outside 1-240 chars, so the program must never silently
    # carry an extra byte or a second line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 240, "entry outside the 1-240 char gate"
    assert "\n" not in written, "entry must be a single line"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
