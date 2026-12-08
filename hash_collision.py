"""Demonstrate data loss when collisions are not handled."""


def hash_function(key, table_size):
    return key % table_size


def main():
    table_size = 10
    hash_table = [None] * table_size

    hash_table[hash_function(102, table_size)] = "Lance"
    print(hash_table)

    # Both 102 and 112 map to index 2, so this intentionally overwrites Lance.
    hash_table[hash_function(112, table_size)] = "Alex"
    print(hash_table)


if __name__ == "__main__":
    main()
