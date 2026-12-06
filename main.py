from pathlib import Path


ROAST = (
    "My AI agent hired three agents to save me five minutes, "
    "so my procrastination has a burn rate."
)


def main() -> None:
    if not 1 <= len(ROAST) <= 160 or not ROAST.strip():
        raise ValueError("The roast must contain 1–160 characters.")
    if ROAST.count(".") != 1 or not ROAST.endswith("."):
        raise ValueError("The roast must have exactly one terminal period.")
    if any(character in ROAST for character in "\n\r!?"):
        raise ValueError("The roast must be a single sentence on one line.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ROAST.encode("utf-8"))


if __name__ == "__main__":
    main()
