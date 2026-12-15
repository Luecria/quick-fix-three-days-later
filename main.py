"""Emit one status line about a quick fix that became a rewrite."""

from pathlib import Path

# The whole entry: one cheerful status line, bug included.
STATUS = "✅ Day 3 update: the five-minute pagination fix is done — auth rewritten, database migrated, 4,000 lines renamed for clarity. Pagination is still off by one, but now it's off by one in a beautiful codebase ✨"


def validate():
    assert 1 <= len(STATUS) <= 280
    assert STATUS.strip()
    assert "\n" not in STATUS and "\r" not in STATUS


def main():
    validate()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(STATUS.encode("utf-8"))
    print(STATUS)
    print(f"Characters: {len(STATUS)}")


if __name__ == "__main__":
    main()
