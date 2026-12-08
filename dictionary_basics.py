"""Retrieve, insert, update, and delete dictionary entries."""


def main():
    students = {"Lance": 95, "Alex": 85, "Sarah": 92}

    # Each name is a key associated with a mark.
    print(students["Lance"])
    students["John"] = 88
    students["Lance"] = 98
    del students["Alex"]
    print(students)


if __name__ == "__main__":
    main()
