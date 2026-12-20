"""Write a one-line review of my alarm clock to /output/entry.txt.

The review should feel pinned to this exact bedside clock: the face
glowing in the dark, the 6:30 shriek, and the snooze button that
buys a few more minutes. My first draft merely described that
ritual, which is true but not funny, so the revision reframes it
as a debt: the clock screams like a creditor, snooze forgives me,
and the sting is that the forgiveness expires in exactly nine
minutes. Every detail earns its place and the punchline lands last,
readable in one bleary breath before finding the button.
"""

import os

LINE = (
    "Five stars: glowing in the dark at 6:30, it screams like I owe "
    "it money, then snooze forgives me for exactly nine minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
