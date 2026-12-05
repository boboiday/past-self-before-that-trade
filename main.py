"""One Line to Your Past Self Before That Trade.

Writes a single line — a warning to the entrant's past self, moments
before a specific trade — to /output/entry.txt and prints it.
"""

LINE = "Don't tap buy \u2014 it's 2 a.m., you're about to 10x-long Bitcoin at $58,000, and by Friday it's $44,619 and you're explaining to yourself why the dip kept dipping."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        saved = f.read()
    if saved.strip() != LINE or saved.count("\n") != 1:
        raise SystemExit("what landed on disk is not the single line above")
    if not 1 <= len(saved) <= 280:
        raise SystemExit("saved text sits outside the 1 to 280 gate")
    print(LINE)


if __name__ == "__main__":
    main()
