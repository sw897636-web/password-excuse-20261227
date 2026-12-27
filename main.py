"""Entry for the make.fun bounty 'Forgot Your Password Again'.

Writes the one-line excuse to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, or /output when it is not set.
Pure Python standard library, no network.
"""

import os

ENTRY = (
    "My password was my new phone number; I switched carriers in "
    "March, and that number now belongs to a plumber in Ohio."
)


def check_gate(text):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {out_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
