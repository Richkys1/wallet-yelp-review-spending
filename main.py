"""A worn-out wallet reviews its owner's spending, Yelp-style."""

import os

LINE = (
    "★★☆☆☆ Would not be carried again: $73 for a 2 a.m. 'emergency' "
    "waffle maker, $16/mo for a gym app unopened since March, yet he "
    "pats me like I'm his savings account."
)


def validate(text):
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    assert text.encode("utf-8").decode("utf-8") == text, "entry must be UTF-8"
    return text


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
