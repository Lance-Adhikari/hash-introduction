# Hash Introduction

Five Python examples of hashing and key-based lookup.

- `dictionary_basics.py`: retrieve, insert, update, and delete key-value pairs.
- `simple_hash_function.py`: map integer keys to indices with `key % table_size`.
- `simple_hash_table.py`: store and retrieve values at calculated array positions.
- `hash_collision.py`: demonstrate an overwrite when two keys share an index.
- `keyword_detection.py`: check words against a small keyword set.

Run any example with Python, such as `python dictionary_basics.py`. No extra packages are required.

The array examples intentionally omit collision handling. Real hash tables resolve collisions, for example through chaining or open addressing. Lookup is O(1) on average and O(n) in the worst case under standard constant-cost key assumptions.

Hash-table hashing supports fast lookup. Cryptographic hashing produces fingerprints for integrity-related uses, including digital signatures and linked blocks; a hash alone is not a digital signature.
