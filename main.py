"""Christmas Day Bitcoin Call entry.

Writes one tight, grounded Bitcoin outlook to /output/entry.txt
(or $BTC_CALL_OUTPUT when set, for local testing).

Python 3.13 standard library only. No network, no randomness, no
timestamps: the output is byte-identical on every run.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, after crashing to $40,800 "
    "on 5 December \u2014 its lowest since January 2024 \u2014 and 63% below "
    "its $126,080 all-time high. The rout was driven by record US spot ETF "
    "outflows: $6.2bn in November, the worst month since the funds launched, "
    "with $1.4bn more leaving in the first four December sessions. The "
    "Federal Reserve decides rates on 9 December; a cut would ease the macro "
    "squeeze, a hold would extend it. Against that, new supply stays capped "
    "at 450 BTC a day after the 2024 halving, and the 5 December washout "
    "flushed leveraged longs. Call: $52,000 on Christmas Day, range "
    "$44,000\u2013$58,000, confidence 55%. Wrong if ETF outflows run past "
    "$2bn more in December or the Fed holds and BTC breaks $40,000."
)

OUTPUT_PATH = os.environ.get("BTC_CALL_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Sealed-gate self-check: UTF-8 text of 1 to 800 characters, not
    # only whitespace. Refuse to write anything that would fail it.
    if not (1 <= len(ENTRY) <= 800) or not ENTRY.strip():
        raise SystemExit(
            "entry text fails the 1-800 character gate: "
            f"{len(ENTRY)} characters"
        )
    path = OUTPUT_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
