"""One-line review of being human (make.fun bounty)."""
import os

LINE = (
    "3/5: Amazing graphics, terrible battery life, "
    "needs sleep and snacks to function, and the tutorial "
    "never ends. Would be human again, reluctantly."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
