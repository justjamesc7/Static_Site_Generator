from gencontent import *


def main():
    set_up_directory("public")
    recursive_copy("static", "public")
    generate_pages_recursive(
        "content",
        "template.html",
        "public"
    )


if __name__ == "__main__":
    main()
