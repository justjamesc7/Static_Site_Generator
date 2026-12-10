import sys

from gencontent import *


def main():
    base_path = sys.argv[1] if len(sys.argv) > 1 else "/"
    set_up_directory("docs")
    recursive_copy("static", "docs")
    generate_pages_recursive(
        base_path,
        "content",
        "template.html",
        "docs"
    )


if __name__ == "__main__":
    main()
