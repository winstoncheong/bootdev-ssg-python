from pathlib import Path

from copy_static import copy_contents


def main():
    root = Path(__file__).resolve().parent.parent
    copy_contents(str(root / "static"), str(root / "public"))


if __name__ == "__main__":
    main()
