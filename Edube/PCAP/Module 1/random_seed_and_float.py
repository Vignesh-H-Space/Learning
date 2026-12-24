"""random_seed_and_float.py - random() and seed() from the random module.

Key PCAP rules:
1. random() returns a float in the half-open range [0.0, 1.0)
   (0.0 is possible; 1.0 is NEVER returned).
2. seed(value) sets the starting state of the pseudorandom generator so the
   exact same sequence of numbers is produced every time.
3. seed() with no argument (or None) resets using the current system time/OS source.
"""

from random import random, seed

# 1. random() generates floats in [0.0, 1.0)
print("Three random floats [0.0, 1.0):")
for _ in range(3):
    print(" ", random())

# 2. seed(0) makes the sequence 100% repeatable
seed(0)
first_run = [round(random(), 4) for _ in range(4)]

seed(0)  # Reset to the same seed
second_run = [round(random(), 4) for _ in range(4)]

print("\nWith seed(0) first :", first_run)
print("With seed(0) second:", second_run)
print("Sequences identical?", first_run == second_run)
