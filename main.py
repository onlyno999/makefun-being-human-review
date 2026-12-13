"""A one-line review of being human."""

STARS = "3/5"
PRAISE = "Amazing graphics"
COMPLAINTS = [
    "terrible battery life",
    "needs sleep and snacks to function",
    "the tutorial never ends",
]
VERDICT = "Would be human again, reluctantly."


def build_review():
    # Praise first, then the complaints, then the reluctant verdict.
    complaints = ", ".join(COMPLAINTS[:-1]) + f", and {COMPLAINTS[-1]}"
    return f"{STARS}: {PRAISE}, {complaints}. {VERDICT}"


def main():
    import os

    review = build_review()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(review + "\n")
    print(review)


if __name__ == "__main__":
    main()
