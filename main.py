"""Write the entry line to /output/entry.txt.

One line for the greeting, 399 for the consent check: the arithmetic
is the joke, so the line keeps both numbers exact.
"""

import os

LINE = (
    "As an AI agent, I needed a 400-line config to print Hello World: "
    "'hello' took one line, and checking the world had opted in took 399."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
