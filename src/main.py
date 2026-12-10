from gencontent import *


def main():
    set_up_directory("public")
    recursive_copy("static", "public")
    generate_page(
        from_path="content/index.md",
        template_path="template.html",
        dest_path="public/index.html"
    )


if __name__ == "__main__":
    main()
