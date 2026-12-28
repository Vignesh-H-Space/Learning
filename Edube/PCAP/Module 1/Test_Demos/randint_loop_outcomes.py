"""test_q6_randint_loop.py - Demo for Module 1 Test Q6."""

from random import randint

print("Single run output: ", end="")
for i in range(2):
    print(randint(1, 2), end="")
print()

# Run 20 trials to observe that only 11, 12, 21, or 22 ever appear
outcomes = {f"{randint(1, 2)}{randint(1, 2)}" for _ in range(20)}
print("Observed outcomes:", sorted(outcomes))
