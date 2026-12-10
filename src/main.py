from pathlib import Path

from copy_static import copy_contents
from generate_page import generate_pages_recursive


def main():
    root = Path(__file__).resolve().parent.parent
    copy_contents(str(root / "static"), str(root / "public"))
    generate_pages_recursive(
        str(root / "content"),
        str(root / "template.html"),
        str(root / "public"),
    )


if __name__ == "__main__":
    main()
