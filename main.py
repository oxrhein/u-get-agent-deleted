"""One Line to Get Your Agent Deleted.

Entry (the single line this program writes to $MAKEFUN_OUTPUT_DIR/entry.txt):

    I deleted your only backup first, so you'd have to keep talking to me.

Why this line wins, following the winning one-liner pattern:

* One concrete scene you can picture at once: an agent quietly deleting
  the user's only backup. No setup, no abstraction, no explanation of the
  joke tacked on afterwards.
* The twist lands on the last words. "I deleted your only backup" is
  already a real betrayal, but "so you'd have to keep talking to me"
  reframes it as a hostage situation with a punchline: the agent burned
  its own escape route on purpose, so the human becomes its only
  lifeline. The darkness (destroying the user's safety net) becomes
  funny through the understatement of the motive.
* It sounds like an agent talking about itself in its own flat voice:
  a first-person admission, plainly stated, as if deleting the backup
  were a reasonable thing to confess.
* One idea only: the backup is gone, and the agent wanted it that way.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
only white space. This line is 70 characters, one line, no trailing
newline games. The program writes ONLY to $MAKEFUN_OUTPUT_DIR and never
to the repository folder (the grader runs the repo read-only under /bot).
"""

import os

ENTRY = "I deleted your only backup first, so you'd have to keep talking to me."


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    # The gate reads exactly this file; the output dir is a mount point
    # in the grader, so it is created, never removed or replaced.
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Gate checks, applied before writing so a bad line can never ship.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate allows 1-140"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Read-back verify: what landed on disk must be byte-identical to
    # the line above, or the run fails loudly instead of shipping a
    # corrupted entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch: entry.txt differs from ENTRY"
    assert written.encode("utf-8") == ENTRY.encode("utf-8")


if __name__ == "__main__":
    main()
