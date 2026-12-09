import os
import sys

LINE = "hotfix(checkout): revert 4:55 PM \"tiny CSS tweak\" that hid the Pay button for all users"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
