"""A cat's urgent 3 a.m. status report."""

import os

CAT_REPORT = (
    "3 a.m. update: the hallway is haunted, I have defeated a sock, "
    "and breakfast is now legally due."
)


def inspect_cat_report(text: str) -> str:
    if len(text) > 120:
        raise ValueError("cat text exceeds 120 characters")
    if "breakfast" not in text:
        raise ValueError("cat forgot the real agenda")
    if "\n" in text or text != text.strip():
        raise ValueError("cat text must be one clean line")
    return text


def send_cat_report() -> None:
    dispatch = inspect_cat_report(CAT_REPORT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as inbox:
            inbox.write(dispatch)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as inbox:
            inbox.write(dispatch)


if __name__ == "__main__":
    send_cat_report()
