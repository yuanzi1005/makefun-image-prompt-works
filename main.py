"""One reusable image prompt plus the concrete detail it forces."""

import os

PROMPT = (
    "[subject] seen from a doorway at 7 a.m., a chipped enamel mug "
    "in the foreground, rain beading on the window behind it, no people"
)
DETAIL = "a chipped enamel mug in the foreground"
# The mug is the anchor: any subject still reads as a lived-in morning.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    entry = PROMPT + "\n" + DETAIL + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry, end="")


if __name__ == "__main__":
    main()
