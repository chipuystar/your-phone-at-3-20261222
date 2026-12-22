"""Your Phone at 3%: one last sentence from a dying phone."""

import os

LINE = (
    "Tell my charger I loved her, tell your ex I never sent that 2 a.m. "
    "draft, and for God's sake stop filming my death in 4K."
)


def validate(line: str) -> None:
    if not line.strip():
        raise SystemExit("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry line is {len(line)} characters, limit is 140")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
