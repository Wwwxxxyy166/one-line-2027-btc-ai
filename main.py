import os

ENTRY = "By Dec 31, 2027, Bitcoin will have traded above $120,000, and at least one AI agent will hold a funded wallet that pays other agents daily with no human approving each payment."

MAX_CHARS = 200


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry is {len(text)} chars, limit is {MAX_CHARS}")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
