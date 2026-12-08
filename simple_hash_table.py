"""Store and retrieve values in an array using hashed indices."""


def hash_function(key, table_size):
    return key % table_size


def main():
    table_size = 10
    hash_table = [None] * table_size

    # These keys map to different slots; collision handling is not implemented.
    hash_table[hash_function(102, table_size)] = "Lance"
    hash_table[hash_function(105, table_size)] = "Alex"
    hash_table[hash_function(109, table_size)] = "Sarah"
    print(hash_table)

    # Recalculate the same index to retrieve the stored value.
    index = hash_function(102, table_size)
    print(hash_table[index])


if __name__ == "__main__":
    main()
