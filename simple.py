from toon import encode, decode

# Simple object
sample = encode({"name": "Alice", "age": 30})
# name: Alice
# age: 30
print(sample)

# Tabular array (uniform objects)
sample = encode([{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}])
# [2,]{id,name}:
#   1,Alice
#   2,Bob
print(sample)

# Decode back to Python
decode("items[2]: apple,banana")
# {'items': ['apple', 'banana']}