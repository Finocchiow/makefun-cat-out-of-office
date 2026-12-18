"""Cat's Out-of-Office: one auto-reply line, written to /output/entry.txt.

The joke is built in three beats. First the cat has already done the
most cat thing possible to the incoming mail: reviewed it and knocked
it off the desk, so the sender's message has been handled, just not
the way a human would handle it. Then the stakes rise: with the human
on vacation, the cat is not covering one inbox, it is the entire
company. Finally the company policy lands in the last four words:
closed for naps. The line stays a real out-of-office reply the whole
way through, it just happens to be issued by management with paws.
"""

import os

LINE = (
    "Your email has been reviewed and knocked off the desk. "
    "My human is on vacation, so I am now the entire company, "
    "and we are closed for naps."
)


def main():
    # The gate reads UTF-8 text of 1 to 200 characters from
    # /output/entry.txt; this line is 139 characters, one line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    if os.path.isdir("/output"):
        target = "/output/entry.txt"
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
