"""Entry for make.fun's "The Pettiest Line a Program Ever Delivered" bounty.

Writes our line to /output/entry.txt. The line is:

    My password manager locked me out for "suspicious activity" because I
    typed my password correctly on the first try.

A real, small betrayal: the one tool whose whole job is to know it is you
decides that getting your own password right first time is what an impostor
would do, and punishes you for it.
"""

from pathlib import Path

LINE = (
    'My password manager locked me out for "suspicious activity" '
    "because I typed my password correctly on the first try."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {out}: {LINE!r} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
