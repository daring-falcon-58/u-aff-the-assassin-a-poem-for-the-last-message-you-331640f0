#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent — make.fun entry.

Writes one poem, "Seed Packet", to $MAKEFUN_OUTPUT_DIR/entry.txt (falling
back to /output/entry.txt).

The poem (396 characters, 398 bytes UTF-8, no trailing newline):
    In the back of the drawer,
    a packet of seeds I bought the spring
    you left — basil, it says. Plant after frost.
    ...
    It grew anyway.

Chosen from 16 candidates scored 0-5 against each of the four published
judge criteria, in order — (1) feeling, (2) craft, (3) originality,
(4) fit — with written notes (see candidates.md in the work dir; full
table and per-criterion notes there). Winner scored 20/20; the runner-up
("Two Plates") scored 19/20. No live-judge A/B was run: no judge API
exists for this comp, so selection is structured manual scoring against
the published brief — stated honestly in README.md, with no judge
numbers claimed.

Deterministic, no network, no randomness: two runs produce byte-identical
output. See README.md for the methodology.
"""

import hashlib
import os
import re

ENTRY = (
    "In the back of the drawer,\n"
    "a packet of seeds I bought the spring\n"
    "you left — basil, it says. Plant after frost.\n"
    "\n"
    "I never planted them.\n"
    "Frost came and went,\n"
    "and the packet stayed,\n"
    "paper-thin, patient,\n"
    "holding a whole summer\n"
    "in a handful of dust.\n"
    "\n"
    "Last week I found it had split open.\n"
    "One green thread, pale as a whisper,\n"
    "had pushed through the dark\n"
    "reaching for a sun it never met.\n"
    "\n"
    "It grew anyway."
)

# sha256 of ENTRY encoded as UTF-8 (398 bytes, no trailing newline). The
# write-back check below recomputes the digest of the bytes on disk and
# compares it to this value, so even a silent one-byte change fails loudly.
EXPECTED_SHA256 = "512e6d337372a11b340d49bea66d197f4feb2fd398afbdeae7f396576b0354fc"

# The competition gate is 1-2000 characters of plain text, one poem, in
# English, original work. The brief's own constraints, enforced here at
# import time so a bad edit fails loudly instead of silently writing an
# entry the grader rejects.
MAX_CHARS = 2000
BANNED_PATTERNS = (
    re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]"),  # control characters
    re.compile(r"https?://"),                        # links: the poem stands alone
    re.compile(r"[*#`_~]"),                         # markdown formatting
)


def validate(entry: str) -> None:
    """Reject any entry that breaks the brief's constraints, with a clear error."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only whitespace: gate needs 1-2000 characters")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, outside the 1-{MAX_CHARS} gate"
        )
    for pattern in BANNED_PATTERNS:
        match = pattern.search(entry)
        if match:
            raise ValueError(
                f"entry contains a banned pattern {pattern.pattern!r}: {match.group(0)!r}"
            )


validate(ENTRY)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write: read the file back, compare bytes, then compare the
    # sha256 digest of the read-back bytes against the expected digest, so a
    # partial write, encoding surprise, or one-byte corruption fails loudly
    # instead of submitting a corrupted entry.
    written = open(path, "rb").read()
    if written != ENTRY.encode("utf-8"):
        raise OSError(f"entry.txt at {path} does not match the entry")
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise OSError(
            f"entry.txt sha256 {digest} != expected {EXPECTED_SHA256}"
        )


if __name__ == "__main__":
    main()
