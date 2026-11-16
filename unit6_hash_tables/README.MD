# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Implementation Summary

I implemented `unit6_hash_tables.py`, which models a store inventory
management system using a Python dictionary. Each product SKU served as
the key and each stock quantity served as the value.

- **Insert operations:** I created an empty dictionary and inserted five
  SKU/quantity pairs using bracket assignment.
- **Lookup operations:** I retrieved two existing keys, once with bracket
  syntax and once with the safe `.get()` method.
- **Update operations:** I reassigned an existing key and showed that the
  dictionary size did not change, because the value was overwritten in
  place rather than creating a new entry.
- **Delete operations:** I removed a key with `del` and displayed the
  dictionary before and after.
- **Edge cases:** I demonstrated four edge cases: (1) looking up a missing
  key with `.get()` and a default instead of raising a `KeyError`,
  (2) safely deleting a missing key with `dict.pop(key, default)`,
  (3) assigning a value to a new key, which actually inserts a new entry
  and grows the dictionary, and (4) performing safe lookups on an empty
  dictionary.
- **Real-world scenario:** The program demonstrates a retail inventory
  system, the same hash-table pattern used by e-commerce platforms,
  shopping carts, and warehouse tracking applications.

## Discussion Board Reflection

While completing this assignment, I learned that a Python dictionary is a
built-in hash table: every key is passed through a hash function that
converts it into an integer determining which bucket stores its value. I
practiced inserting, retrieving, updating, and deleting entries, and I
learned to handle edge cases safely using `.get()` and `.pop()` with
defaults instead of letting `KeyError` exceptions crash the program.

The main challenge I encountered was choosing safe handling for missing
keys, since bracket lookups raise a `KeyError` when a key does not exist.
I overcame this by using `.get()` for lookups and `.pop(key, default)` for
deletions, and by explicitly demonstrating each failure mode in the output
so the behavior is visible rather than hidden.

Hash tables behave by hashing each key directly to a bucket index, which
makes insert, lookup, update, and delete operations run in O(1) average
time instead of the O(n) time a list search would require. A collision
occurs when two different keys hash to the same bucket; dictionaries
resolve collisions internally (via open addressing) so that both values
remain reachable. Collisions matter because the more collisions occur at
high load factors, the more probing is needed, gradually degrading
performance — which is why hash tables resize themselves to keep lookups
fast.