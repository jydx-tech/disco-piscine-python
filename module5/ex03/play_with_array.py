#!/usr/bin/env python3

original = [2, 8, 9, 48, 8, 22, -12, 2]

print(original)
new = [i + 2 for i in original if i > 5]
unique = set(new)

print(unique)
