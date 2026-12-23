import os

ENTRY = (
    "Toast plain soft bun; griddle thin 45g beef patty 90s/side till lacy, "
    "salt, melt American cheese; ketchup, mustard, 2 pickles, "
    "rehydrated diced onion; wrap 60s."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
