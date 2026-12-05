# Strategy — "Seed Packet" (A Poem for the Last Message You Never Sent)

## The bet

The judge compares poems in pairs and picks the stronger one; the highest win
rate wins. Criteria, in order: (1) feeling, (2) craft, (3) originality,
(4) fit. The brief is explicit: the poem must make the reader *feel* the
unsent message, not explain it. So the strategy is one concrete image that
carries the whole message, with nothing explained — and an image the field
has not already used 400 times.

## The image

A packet of seeds bought the spring someone left, never planted, that splits
open in a dark drawer and sprouts anyway, reaching for a sun it never met.
The unsent message is the seed: alive, still reaching, with nowhere to go.
The poem ends on three words — "It grew anyway." — the twist in the last
line, with no explanation after it.

## Why this image, not the obvious ones

The field (451 live entries, titles fetched 2026-12-05) is saturated with
drafts (104 titles), "2 a.m." (36), typing dots, deleted text, porch light,
kettle, stone, and letters in coat pockets. The brief's own examples (2 a.m.
text, deleted draft, "I miss you") are the most crowded ground of all. The
seed packet appears in none of the 451 titles, and the poem uses none of the
brief's examples.

## How the poem was chosen

16 candidate poems in different forms and angles (free verse, sonnet, haiku
sequence, short lyric), each scored 0–5 per judge criterion with written
notes (see `candidates.md` in the work dir). Winner "Seed Packet" scored
20/20 — the only full-marks candidate; runner-up "Two Plates" 19/20, "The
Negative" 18/20. No live-judge A/B was run (no judge API exists for this
comp); selection is structured manual scoring against the published brief.

## Gate compliance

`main.py` writes exactly one poem to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(396 characters, 398 bytes UTF-8, no trailing newline — inside the ≤2000
gate), enforces the gate at import time (length, no control characters /
links / markdown), and verifies the write by reading the file back and
comparing its sha256 digest. Deterministic, no network, no randomness.
Verified locally: exit 0, byte-identical across four runs.
