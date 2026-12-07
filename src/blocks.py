def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    stripped_blocks = [b.strip() for b in blocks]
    non_empty_stripped_blocks = [b for b in stripped_blocks if b != ""]

    return non_empty_stripped_blocks
