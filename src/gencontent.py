import os
import shutil

from blocks import markdown_to_html_node


def set_up_directory(path: str) -> None:
    if os.path.exists(path):
        shutil.rmtree(path)
    os.mkdir(path)


def recursive_copy(source: str, destination: str) -> None:
    for name in os.listdir(source):
        full_source_path = os.path.join(source, name)
        full_destination_path = os.path.join(destination, name)
        if os.path.isfile(full_source_path):
            print(f"Copying {name} to {full_destination_path}.")
            shutil.copy(full_source_path, full_destination_path)
        else:
            print(f"Copying directory {name} to {full_destination_path}.")
            os.mkdir(full_destination_path)
            recursive_copy(full_source_path, full_destination_path)


def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    h1_prefix = "# "
    for line in lines:
        if line[0:2] == h1_prefix:
            return line[2:].strip()
    raise ValueError("Markdown contains no h1 header.")


def generate_page(base_path: str, from_path: str, template_path: str, dest_path: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        markdown = f.read()
    with open(template_path, "r") as t:
        template = t.read()

    html_node = markdown_to_html_node(markdown)
    html = html_node.to_html()
    title = extract_title(markdown)
    html_with_title_and_content = template.replace("{{ Title }}", title).replace("{{ Content }}", html)

    html_with_title_content_and_base_path = html_with_title_and_content.replace(
        "href=\"/",
        f"href=\"{base_path}"
    ).replace(
        "src=\"/",
        f"src=\"{base_path}"
    )

    dest_dir = os.path.dirname(dest_path)
    os.makedirs(dest_dir, exist_ok=True)
    with open(dest_path, "w") as w:
        w.write(html_with_title_content_and_base_path)


def generate_pages_recursive(base_path: str, dir_path_content: str, template_path: str, dest_dir_path: str) -> None:
    for name in os.listdir(dir_path_content):
        full_dir_path_content = os.path.join(dir_path_content, name)
        full_dest_dir_path = os.path.join(dest_dir_path, name)
        is_markdown: bool = name[-3:] == ".md"
        if os.path.isfile(full_dir_path_content) and is_markdown:
            dest_html_name = name.replace(".md", ".html")
            file_full_dest_dir_path = os.path.join(dest_dir_path, dest_html_name)
            generate_page(base_path, full_dir_path_content, template_path, file_full_dest_dir_path)
        elif os.path.isfile(full_dir_path_content):
            continue
        else:
            generate_pages_recursive(base_path, full_dir_path_content, template_path, full_dest_dir_path)
