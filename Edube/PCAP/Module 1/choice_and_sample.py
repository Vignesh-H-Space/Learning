"""choice() and sample() from the random module.

Why not randint() for lotteries?
- randint() has no memory of previous draws, so values can repeat.
- choice(seq) picks 1 element from a sequence.
- sample(seq, k) picks k UNIQUE positions without modifying the original sequence.
"""

from random import randint, choice, sample

# 1. randint() in a loop can produce duplicates (sampling WITH replacement)
repeated_draws = [randint(1, 10) for _ in range(10)]
print("10 randint(1, 10) draws (repeats likely):", repeated_draws)

# 2. choice() picks a single element (not wrapped in a list)
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("Single choice:", choice(my_list))
print("Random vowel:", choice("AEIOU"))

# 3. sample() picks k unique elements (sampling WITHOUT replacement)
print("Sample of 5:", sample(my_list, 5))
print("Sample of 10 (shuffled copy):", sample(my_list, 10))
print("Original list unchanged:", my_list)

# 4. Lottery example using range directly (6 unique numbers from 1..49)
lottery = sample(range(1, 50), 6)
print("Lottery numbers:", sorted(lottery))
