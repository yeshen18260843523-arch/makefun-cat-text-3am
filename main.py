"""Dispatch from the hallway, 3 a.m."""

CAT_DISPATCH = " ".join([
    "3 a.m. update: the hallway is haunted,",
    "I have defeated a sock,",
    "and breakfast is now legally due.",
])


def check_dispatch(text):
    if len(text) > 120:
        raise ValueError(len(text))
    if "sock" not in text:
        raise ValueError("the sock victory is non-negotiable")
    if "\n" in text or not text.endswith("."):
        raise ValueError("one finished line only")
    return text


def send_dispatch():
    message = check_dispatch(CAT_DISPATCH)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as phone:
            phone.write(message)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as phone:
            phone.write(message)


if __name__ == "__main__":
    send_dispatch()
