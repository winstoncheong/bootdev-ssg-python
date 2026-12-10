import sys
from pathlib import Path

from copy_static import copy_contents
from generate_page import generate_pages_recursive


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    root = Path(__file__).resolve().parent.parent
    copy_contents(str(root / "static"), str(root / "docs"))
    generate_pages_recursive(
        str(root / "content"),
        str(root / "template.html"),
        str(root / "docs"),
        basepath,
    )


if __name__ == "__main__":
    main()
