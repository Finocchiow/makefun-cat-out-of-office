"""Cat's Out-of-Office — one-line auto-reply entry.

Writes the entry line to /output/entry.txt (program/v1 contract).
"""
import os

LINE = (
    "Your email has been reviewed and knocked off the desk. "
    "My human is on vacation, so I am now the entire company, "
    "and we are closed for naps."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
