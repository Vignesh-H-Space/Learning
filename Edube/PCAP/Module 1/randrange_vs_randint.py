"""randrange() vs randint() from the random module.

Memory trick:
- randrange(...) -> behaves like range() (right side EXCLUDED)
- randint(a, b)  -> INclusive on both ends (equivalent to randrange(a, b + 1))
"""

from random import randrange, randint

# 1. Your lesson's example: first three only have [0], last has [0, 1]
print("Lesson example:", end=" ")
print(randrange(1), end=" ")
print(randrange(0, 1), end=" ")
print(randrange(0, 1, 1), end=" ")
print(randint(0, 1))

# 2. Rolling a 6-sided die (1 to 6 inclusive)
print("Die roll (randint 1..6):", randint(1, 6))
print("Die roll (randrange 1..7):", randrange(1, 7))

# 3. Picking a random list index -> randrange shines here (stops before len)
colors = ["red", "green", "blue", "yellow"]
idx = randrange(len(colors))  # 0, 1, 2, or 3 (never 4)
print("Random color:", colors[idx])

# 4. Stepping with randrange (randint does NOT support step)
print("Random even number (0..10):", randrange(0, 11, 2))
print("Random countdown (10..2):", randrange(10, 0, -2))
