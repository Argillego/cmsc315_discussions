"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    # HOW A DICTIONARY BEHAVES LIKE A HASH TABLE:
    # A Python dictionary is a built-in hash table. Each key (e.g., a
    # product SKU) is passed through a hash function, which converts it
    # into an integer that determines which "bucket" the value is stored
    # in. Because the hash directly points to a bucket, inserting,
    # looking up, updating, and deleting entries take O(1) average time
    # -- the program does NOT need to scan every entry the way a list
    # search would (O(n)).

    # Create an empty dictionary to model a store inventory system:
    # key = product SKU (string), value = quantity in stock (int).
    inventory = {}

    # Insert 5 key-value pairs. Each put is O(1) average: the SKU is
    # hashed to a bucket index and the quantity is stored there.
    inventory["SKU100"] = 15   # insert new key-value pair
    inventory["SKU200"] = 9
    inventory["SKU300"] = 42
    inventory["SKU400"] = 7
    inventory["SKU500"] = 23

    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")
    # (TODO completed above: 5 pairs inserted into the 'inventory' dict)
    print("Inserted 5 inventory records. Current inventory:")
    print(inventory)

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    # HOW LOOKUP WORKS:
    # inventory[key] re-hashes the key, jumps straight to its bucket,
    # and returns the stored value in O(1) average time -- no scanning.
    # We use .get() with a default as a safe-lookup variant that never
    # raises an error when a key is absent.
    sku_a = inventory["SKU100"]        # direct bracket lookup
    sku_b = inventory.get("SKU300")    # safe .get() lookup

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")
    # (TODO completed above: two existing keys retrieved)
    print(f"Lookup SKU100 (bracket syntax):  quantity = {sku_a}")
    print(f"Lookup SKU300 (.get() method):   quantity = {sku_b}")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    # WHAT HAPPENS ON UPDATE:
    # Assigning a new value to an existing key does NOT create a second
    # entry. The hash maps to the same bucket, and the old value is
    # overwritten in place -- so the dictionary size stays the same.
    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")
    # (TODO completed above)
    print(f"Before update: {inventory}  (size = {len(inventory)})")
    inventory["SKU200"] = 99   # existing key -> value replaced, size unchanged
    print(f"After updating SKU200 to 99: {inventory}  (size = {len(inventory)})")
    print("Note: size did NOT change because an existing key was reassigned.")

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    # WHAT HAPPENS ON DELETE:
    # 'del inventory[key]' removes the key-value pair from its bucket.
    # The dictionary shrinks by one, and any later lookup of that key
    # raises a KeyError (which is why safe deletion is shown below).
    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")
    # (TODO completed above)
    print(f"Before delete: {inventory}  (size = {len(inventory)})")
    del inventory["SKU400"]
    print(f"After deleting SKU400: {inventory}  (size = {len(inventory)})")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    # EDGE CASE 1: Lookup a MISSING key.
    # inventory["SKU999"] would raise a KeyError and crash the program.
    # The .get() method instead returns a default (None or our message),
    # which is the safe, production-friendly approach.
    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")
    # (TODO completed below: four edge cases demonstrated and explained)
    print("\nEdge case 1 - Lookup a missing key:")
    result = inventory.get("SKU999", "NOT FOUND (safe .get() returned default)")
    print(f"  get('SKU999') -> {result}")
    print("  Explanation: bracket syntax would raise KeyError; .get() returns a default instead.")

    # EDGE CASE 2: Delete a MISSING key safely.
    # del inventory[key] on a missing key raises KeyError. Using
    # dict.pop(key, default) deletes the entry if it exists but returns
    # the default instead of crashing when it does not.
    print("\nEdge case 2 - Delete a missing key safely:")
    removed = inventory.pop("SKU888", None)
    print(f"  pop('SKU888', None) -> {removed}")
    print(f"  Inventory unchanged: {inventory}  (size = {len(inventory)})")
    print("  Explanation: pop() with a default avoids the KeyError that del would raise.")

    # EDGE CASE 3: "Update" a MISSING key -- this actually INSERTS.
    # Assigning to a key that does not exist creates a brand-new entry
    # and increases the size, which may surprise developers expecting
    # an update-only operation.
    print("\nEdge case 3 - Assign a value to a missing key:")
    print(f"  Before: size = {len(inventory)}")
    inventory["SKU600"] = 5   # key did not exist -> this is an INSERT
    print(f"  After inventory['SKU600'] = 5: size = {len(inventory)}")
    print("  Explanation: assignment to a new key inserts a new pair (size grew).")

    # EDGE CASE 4: Operations on an EMPTY dictionary.
    # An empty dictionary is valid: lookups with .get() return the
    # default, and len() is 0. No errors occur for safe operations.
    print("\nEdge case 4 - Empty dictionary:")
    empty = {}
    print(f"  Empty dict: {empty}, len = {len(empty)}")
    print(f"  Safe lookup on empty dict: {empty.get('SKU100', 'NOT FOUND')}")
    print("  Explanation: safe operations on an empty hash table simply find no bucket entry.")

    # ===============================
    # CUSTOM REAL-WORLD SCENARIO
    # ===============================
    # Real-world application: STORE INVENTORY MANAGEMENT.
    # This entire program models a retail inventory system: each SKU is
    # a unique product identifier (an ideal hash key because it is
    # unique and stable), and each quantity is the value. A cashier or
    # warehouse app can look up any product's stock in O(1) average
    # time even with millions of SKUs, update counts instantly when
    # items sell or restock, and delete discontinued products. This is
    # the same pattern used by e-commerce platforms, shopping carts,
    # and warehouse tracking software.

    print("\n=== CUSTOM SCENARIO: STORE INVENTORY MANAGEMENT ===")
    print("Final inventory state:")
    for sku, qty in inventory.items():
        print(f"  {sku}: {qty} units in stock")
    print(f"Total distinct products tracked: {len(inventory)}")


if __name__ == "__main__":
    main()