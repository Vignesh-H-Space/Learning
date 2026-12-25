"""namespaces_and_private_entities.py - Demos for Quiz Q1, Q2, and Q4.

- Q1: A namespace is a space in which names exist (globals(), module.__dict__).
- Q2: 'from math import pi' imports pi into the current namespace.
- Q4: Leading '_' or '__' marks a module entity as private-by-convention
      (excluded when using 'from sample_mod import *').
"""

# Q2: Importing pi from math
from math import pi
print("Q2 -> pi from math:", pi)

# Q1: Inspecting names in our current namespace
print("Q1 -> 'pi' in globals()?", "pi" in globals())

# Q4: Wildcard import skips _single_private and __double_private
from sample_mod import *

print("Q4 -> public_var imported:", public_var)
print("Q4 -> '_single_private' in globals()?", "_single_private" in globals())
print("Q4 -> '__double_private' in globals()?", "__double_private" in globals())

# Note: direct 'import sample_mod' can still read them (they are convention-private)
import sample_mod
print("Q4 -> Direct access still works:", sample_mod._single_private)
