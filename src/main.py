from textnode import TextNode, TextType


def main():
    test_node = TextNode("Test node", TextType.TEXT, "test.url")
    print(test_node)


if __name__ == "__main__":
    main()
