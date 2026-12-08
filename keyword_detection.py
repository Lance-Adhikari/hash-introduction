"""Use set membership to recognize a small selection of keywords."""


def main():
    # This is a demonstration subset, not the complete Python keyword list.
    keywords = {"for", "while", "if", "else", "in"}
    words = ["for", "number", "in", "numbers"]

    for word in words:
        if word in keywords:
            print(word, "is a keyword")
        else:
            print(word, "is not a keyword")


if __name__ == "__main__":
    main()
