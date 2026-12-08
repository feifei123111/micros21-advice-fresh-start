"""One line of advice for a fresh start.

Writes a single concrete, actionable sentence of advice for someone
starting over to /output/entry.txt.
Contest limit: 1-120 characters, one sentence, plain words.
"""


import os


def morning_routine():
    return "Make your bed, eat something real, and walk out before nine"


def fresh_start():
    return (
        " — a new life starts with a new morning, not a new plan."
    )


def build_entry():
    return morning_routine() + fresh_start()


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 120, f"entry is {len(entry)} chars"
    assert entry.count(".") <= 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
