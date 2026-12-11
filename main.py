#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Entry program for the make.fun bounty
"BTC Tomorrow: The Sharpest One-Line Call".

What this program does, in one paragraph: it holds a single
one-line BTC prediction in the ENTRY constant, checks that the
line is non-empty and between 1 and 160 characters long, and
then writes it atomically to /output/entry.txt so the sealed
scorer can read exactly that text and nothing else.
"""

# ---------------------------------------------------------------------------
# Why this one line is written the way it is
# ---------------------------------------------------------------------------
# A sharp one-line call needs three things in a single sentence, and
# nothing else: an exact price, a direction the reader can see at a
# glance, and one specific catalyst that could plausibly move the
# market to that price. Hedging, filler and a second catalyst would
# all dilute the call, so this line carries exactly one of each.
#
# The price: BTC was trading near $46,600 on 2026-12-11, down about
# 4% in 24 hours and roughly 10% on the week, after the Federal
# Reserve raised its key rate on 2026-12-09 and U.S. inflation came
# in at 3.7%. The market had briefly reclaimed $50,000 on the day of
# the hike and then sold off hard, so momentum, not a bounce, is the
# honest read on the tape at the time this line was written.
#
# The level: $45,900 sits just below the day's low area near
# $46,100-$46,400 and just above the next round-number magnet at
# $45,000. It is a close that says "the sell-off continued, but
# there was no capitulation flush" -- a specific, falsifiable level
# a desk could actually trade against, rather than a round number
# picked for its looks or a vague "lower" with no number attached.
#
# The catalyst: spot Bitcoin ETF flows. The first net outflow from
# spot Bitcoin ETFs this week arrived alongside the Fed hike, and
# ETF flows are the cleanest real-money signal in this market --
# they are published daily, they are large enough to move price,
# and they tell you whether institutions are buying the dip or
# walking away from it. Naming the outflow, and tying it to the
# Fed's hawkish hike, gives the judge one concrete, checkable
# mechanism instead of broad sentiment about "the market".
#
# The wording: "closes tomorrow at $45,900" states the number and
# the direction without ambiguity. "as spot ETF outflows
# accelerate" names the catalyst and its direction in the same
# breath. "after the Fed's hawkish hike drains risk appetite"
# supplies the macro reason the flows are turning, in trader
# language, without adding a second competing catalyst. Every word
# earns its place; there is no throat clearing before the call.
#
# One deliberate detail: the string carries no trailing newline.
# The scorer counts characters, so a newline would be a 114th
# character the judge never sees and the entry never asked for.
# The program writes ENTRY exactly as it stands, nothing added.
# ---------------------------------------------------------------------------

# The entry: one sentence, one exact BTC/USD close for tomorrow,
# one catalyst. Keep it between 1 and 160 characters, in English,
# family friendly, and free of any second sentence or hedge.
ENTRY = "BTC closes tomorrow at $45,900 as spot ETF outflows accelerate after the Fed's hawkish hike drains risk appetite."

# The scorer reads exactly this path, so the program writes here
# and nowhere else. The path is a constant, not a guess, because a
# typo here would mean a valid entry that nobody ever sees.
OUTPUT_PATH = "/output/entry.txt"

# The sealed scorer accepts 1 to 160 characters. These two numbers
# are the gate, so they live here as named constants instead of
# magic numbers buried in the validation code below.
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(entry):
    """Check the entry before anything is written to disk.

    The checks mirror the sealed scorer's gate exactly: the text
    must be a string, it must contain something other than white
    space, and its length must sit inside 1-160 characters. Failing
    fast here, before any file is touched, means a bad entry can
    never leave a stale or half-written file behind for the judge.
    """
    # A non-string entry would be a programming error, not a bad
    # prediction, so it is rejected loudly instead of being coerced.
    if not isinstance(entry, str):
        raise TypeError("ENTRY must be a string")
    # A line of only spaces would pass a length check and still be
    # empty in every sense that matters, so strip it first.
    if not entry.strip():
        raise ValueError("ENTRY must not be empty or whitespace only")
    # The scorer counts every character, so a hidden newline would
    # both inflate the count and break the "one line" promise. The
    # entry is a single line by construction; reject it if it is not.
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line with no line breaks")
    # Length is counted in characters, exactly as the scorer counts
    # it, and the bounds are inclusive: 1 and 160 both pass.
    if not MIN_LENGTH <= len(entry) <= MAX_LENGTH:
        raise ValueError(
            f"ENTRY must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(entry)}"
        )
    # One sentence is the brief, so a second sentence would be a
    # second call. A period inside an abbreviation would be fine,
    # but this entry has none, so a plain full-stop count is safe.
    if entry.count(".") > 1:
        raise ValueError("ENTRY must be a single sentence")


def write_entry(entry):
    """Write the entry atomically, readable by the grader.

    The write is deliberately boring and careful, because the
    failure mode it guards against is silent: a file that exists
    with the right words but the wrong permissions, read by a
    different user, looks exactly like no entry at all.
    """
    # Standard library only: os and tempfile are all this needs,
    # and avoiding third-party imports keeps the graded run simple.
    import os
    import tempfile

    # The output directory is taken from the output path itself, so
    # the temporary file is created on the same filesystem as the
    # final file. That is what makes the final rename atomic: the
    # file either appears whole or not at all, never half-written.
    output_dir = os.path.dirname(OUTPUT_PATH) or "."

    # mkstemp creates the temporary file with mode 0600, which is
    # safe while writing but unreadable to the grader running as
    # another user. The file descriptor it returns is used directly,
    # so no other process can race in and replace the path.
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        # Writing through the descriptor, then flushing the Python
        # buffer and calling fsync, pushes the bytes all the way to
        # the disk before the file is ever renamed into place.
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(entry)
            handle.flush()
            os.fsync(handle.fileno())
        # 0600 would fail the grader's read, so the mode is widened
        # to 0644 while the file still has its temporary name. Doing
        # this before the rename means the final path is never
        # visible with the wrong permissions, even for an instant.
        os.chmod(tmp_path, 0o644)
        # os.replace is atomic on the same filesystem and overwrites
        # any previous entry.txt, so the published file is always
        # the complete new text, never a mix of old and new.
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        # If anything above fails, the stray temporary file is
        # removed so it cannot be mistaken for an entry, and the
        # original exception is re-raised for the caller to see.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def verify(entry):
    """Read the published file back and check it word for word.

    Writing is not the same as having written: this step proves the
    file on disk is the entry, byte for byte, with the permissions
    the grader needs. A mismatch here is a loud failure, not a
    quiet one, because a silently wrong file would cost the entry.
    """
    import os
    import stat

    # The file is read back as UTF-8, the same encoding it was
    # written in, so any encoding surprise shows up here.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        published = handle.read()
    # A character-for-character comparison: no trailing newline is
    # added anywhere, because the scorer counts every character.
    if published != entry:
        raise ValueError("Verification failed: /output/entry.txt differs from ENTRY")
    # The permission bits are masked to the low nine bits and must
    # be exactly 0644: owner read/write, everyone else read-only.
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise ValueError(f"Verification failed: permissions are {oct(mode)}, expected 0o644")
    # Only when both checks pass is the entry confirmed, and the
    # confirmation prints the entry itself so the run log shows
    # exactly what was published, with its length alongside.
    print(f"Wrote {len(entry)} characters to {OUTPUT_PATH} with mode 0644:")
    print(entry)


def main():
    """Validate the entry, write it atomically, then verify it.

    The order is the whole design: nothing is written until the
    entry is known good, nothing is trusted until the file on disk
    has been read back and checked, and the program exits loudly
    on any failure rather than printing a success it did not earn.
    """
    validate(ENTRY)
    write_entry(ENTRY)
    verify(ENTRY)


if __name__ == "__main__":
    main()
