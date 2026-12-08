"""Map integer keys to table indices using modulo."""


def hash_function(key, table_size):
    # A positive table size gives indices from 0 to table_size - 1.
    return key % table_size


def main():
    table_size = 10
    print(hash_function(102, table_size))
    print(hash_function(105, table_size))
    print(hash_function(109, table_size))


if __name__ == "__main__":
    main()
