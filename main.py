"""Write one short excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, running late — my toddler hid my left shoe in the fridge "
    "by the eggs, and getting it back took ten minutes of serious negotiation."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    target = os.path.join(out_dir, "entry.txt")
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
    except OSError:
        pass
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
