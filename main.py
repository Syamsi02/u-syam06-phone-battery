"""Write the entry line to /output/entry.txt."""

import os

ENTRY = (
    "3% left. You ignored the charger, filmed the concert through me, "
    "and used my last breath to check if your ex viewed your story. Iconic."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
