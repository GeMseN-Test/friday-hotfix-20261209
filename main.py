"""Write the Friday 5 PM hotfix commit line to /output/entry.txt."""

import os

LINE = (
    "fix(checkout): revert 4:52 deploy that charged "
    "312 cards twice; refunds Monday"
)


def main() -> None:
    assert 1 <= len(LINE) <= 100
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
