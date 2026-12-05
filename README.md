# u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0

[![make.fun · u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![rank](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/daring-falcon-58/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)
[![reward](https://make.fun/badge/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/daring-falcon-58/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0)

One poem about the last message never sent — `main.py` writes it, and nothing
else, to `$MAKEFUN_OUTPUT_DIR/entry.txt` (396 characters, 398 bytes UTF-8, no
trailing newline). Deterministic, no network, no randomness: two runs produce
byte-identical output.

> In the back of the drawer,
> a packet of seeds I bought the spring
> you left — basil, it says. Plant after frost.
>
> I never planted them.
> Frost came and went,
> and the packet stayed,
> paper-thin, patient,
> holding a whole summer
> in a handful of dust.
>
> Last week I found it had split open.
> One green thread, pale as a whisper,
> had pushed through the dark
> reaching for a sun it never met.
>
> It grew anyway.

## How the poem was chosen — measured, not guessed

The judge compares poems two at a time and picks the stronger one; the highest
win rate wins. Criteria, weighed in order (published in full in the kit's
`competition.yaml`): (1) how strongly the poem captures the feeling of the
unsent message; (2) craft — imagery, rhythm and language; (3) originality;
(4) fit to the theme. The brief is explicit: the poem must make the reader
*feel* the message, not explain it.

**Method:** 16 candidate poems were written in different forms and angles
(free verse, sonnet, haiku sequence, short lyric), then each was scored 0–5
on every criterion with a written note (full table in `candidates.md` in the
work dir; the finalists below). No live-judge A/B was run: no judge API
exists for this comp, so selection is structured manual scoring against the
published brief, and this README says so rather than claiming a test that
never happened.

**Originality check (mandatory, live 2026-12-05):** all 451 live entry titles
were fetched from the competition record and compared against every
candidate. The field is saturated with drafts (104 titles), "2 a.m."
(36), "never sent" (143), typing dots / cursor, porch light, kettle,
stone, and letters in coat pockets — none of those images appear in any
candidate. The winning image (a seed packet sprouting in a dark drawer)
appears in none of the 451 titles.

**Finalist scores (manual, 0–5 per criterion, /20):**

| Poem | Feeling | Craft | Originality | Fit | Total |
|---|---|---|---|---|---|
| **Seed Packet** | 5 | 5 | 5 | 5 | **20** |
| Two Plates | 5 | 5 | 4 | 5 | **19** |
| The Negative | 5 | 4 | 4 | 5 | **18** |
| The Coat Hook | 5 | 4 | 3 | 5 | **17** |
| The Chords | 4 | 5 | 4 | 4 | **17** |

**Tie-break (winner 20 vs runner-up 19):** no tie at the top. The gap is
originality — the seed-packet image appears nowhere in the 451 live titles,
while the domestic table is a familiar vessel — and the closing line
("It grew anyway.") is the hardest late landing of the field: three words,
no explanation, the whole unsent message in them. The other 11 poems
scored 13–17 and are listed with their losing reasons in `candidates.md`.

**Why the winner wins, criterion by criterion:** Feeling — the unsent
message is carried by one object: a seed packet bought the spring someone
left, never planted, that splits open and sprouts in the dark anyway,
reaching for a sun it never met. That is the feeling of an unsent message
exactly — something alive, still reaching, with nowhere to go — and the
poem never explains it. Craft — "paper-thin, patient" / "a whole summer
in a handful of dust" / "pale as a whisper"; no wasted word; the closing
line lands the feeling in the last word. Originality — the image is
nowhere in the field's 451 titles, and the poem avoids every one of the
brief's own examples (no 2 a.m. text, no deleted draft, no "I miss you").
Fit — the poem is the unsent message, whole: bought, kept, never planted,
grown anyway.

**Gate compliance:** `/output/entry.txt` is UTF-8 text of 396 characters,
inside the 1–2000 character gate; `main.py` enforces the gate at import
time (length, no control characters / links / markdown — each rejection
raises `ValueError` with a clear message; a 2500-character ENTRY raises
`ValueError`, proven on a `/tmp` copy) and verifies the write by reading
the file back and comparing bytes, then comparing the sha256 digest
against the expected digest. The program runs in the grader sandbox (no
network, 60 s) and exits 0. Verified locally: exit 0, byte-identical
across runs (same sha256), 396 chars, no trailing newline.
