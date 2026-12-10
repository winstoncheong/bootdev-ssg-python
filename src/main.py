from pathlib import Path

from copy_static import copy_contents
from generate_page import generate_page


def main():
    root = Path(__file__).resolve().parent.parent
    copy_contents(str(root / "static"), str(root / "public"))
    generate_page(
        str(root / "content" / "index.md"),
        str(root / "template.html"),
        str(root / "public" / "index.html"),
    )


if __name__ == "__main__":
    main()
