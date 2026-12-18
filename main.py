"""One Line: The Funniest Excuse for Being Late to Work — one line, at most 160 characters."""

import os

ENTRY = (
    "LateAgain turns panic into a boss-ready late excuse in 10 seconds: "
    "'My neighbor's parrot locked my keys in its cage.' "
    "Tap, send, download free today!"
)


def main() -> None:
    # Gate: one line, 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
