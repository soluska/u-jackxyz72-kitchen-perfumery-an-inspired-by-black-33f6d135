#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes."""

import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired-by Black Opium (10.00 g batch)
Top: pear fragrance oil 0.30 g, pink pepper oil 0.02 g. Heart: jasmine oil 0.40 g, orange blossom oil 0.30 g, coffee absolute 0.50 g. Base: vanilla oil 0.80 g, patchouli oil 0.03 g, cedarwood oil 0.15 g. Plus perfumer's alcohol 7.50 g. Total 10.00 g.
Mix: put a clean glass vial on a 0.01 g scale, add base, then heart, then top oils; swirl 1 minute. Add alcohol slowly, cap, and shake gently 30 seconds. Label with the date and ingredients.
Macerate 14 days in a dark, cool place, shaking briefly daily for 7 days, then rest 7 more days to cure; strain only if cloudy. The coffee-vanilla warmth should round out as the white flowers soften.
Safety: patch-test 1 drop on the inner elbow and wait 24 h; stop if redness or itching appears. Keep away from eyes, broken skin, children, and flame; do not ingest. Spray lightly on wrists or neck, and avoid fabric stains."""

# (amount as written in the text, grams) for every ingredient in the batch.
AMOUNTS = [
    ("0.30 g", 0.30),  # pear fragrance oil
    ("0.02 g", 0.02),  # pink pepper oil
    ("0.40 g", 0.40),  # jasmine oil
    ("0.30 g", 0.30),  # orange blossom oil
    ("0.50 g", 0.50),  # coffee absolute
    ("0.80 g", 0.80),  # vanilla oil
    ("0.03 g", 0.03),  # patchouli oil
    ("0.15 g", 0.15),  # cedarwood oil
    ("7.50 g", 7.50),  # perfumer's alcohol
]
BATCH_TOTAL_G = 10.00


def self_check() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, limit is 1000"
    # Every public note the recipe is inspired by must actually be named,
    # so the entry cannot silently drift away from its brief.
    public_notes = (
        "coffee",
        "vanilla",
        "jasmine",
        "orange blossom",
        "pear",
        "pink pepper",
        "patchouli",
        "cedar",
    )
    entry_lower = ENTRY.lower()
    for note in public_notes:
        assert note in entry_lower, f"public note {note!r} missing from entry text"
    for written, grams in AMOUNTS:
        assert grams > 0, f"ingredient amount {written!r} must be positive"
        assert written in ENTRY, f"amount {written!r} missing from entry text"
    total = round(sum(grams for _written, grams in AMOUNTS), 2)
    assert total == BATCH_TOTAL_G, f"amounts sum to {total} g, expected {BATCH_TOTAL_G} g"
    assert f"{BATCH_TOTAL_G:.2f} g" in ENTRY, "batch total missing from entry text"


def main() -> None:
    self_check()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote entry.txt ({len(ENTRY)} chars) to {output_dir}")


if __name__ == "__main__":
    main()
