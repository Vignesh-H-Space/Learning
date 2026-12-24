"""import_shadowing_and_aliases.py - PCAP Module 1 exam traps for 'import'.

Key PCAP rules:
1. 'import math' -> must use math.pi; 'from math import pi' -> use pi directly.
2. 'from math import *' -> imports all public entities (skips names starting with '_').
3. Shadowing: whichever comes LAST (your variable or 'from ... import ...') wins!
4. Aliasing ('as'): once you alias a module or entity, the ORIGINAL name is
   no longer available unless imported separately.
"""

# 1. Shadowing trap: local variable vs. 'from math import pi'
pi = 3.14

def my_sin(x):
    return 0.999

print("Before import -> pi =", pi, "| my_sin(0) =", my_sin(0))

from math import pi, sin as my_sin  # Overwrites both 'pi' and 'my_sin'!
print("After import  -> pi =", pi, "| my_sin(0) =", my_sin(0))

# And if you reassign AFTER importing, your local variable wins again:
pi = 999
print("Reassigned    -> pi =", pi)

# 2. Aliasing rule: original name 'math' is NOT in scope here
import math as m

print("\nUsing alias m.sqrt(16):", m.sqrt(16))
try:
    print(math.sqrt(16))  # NameError because 'math' was aliased to 'm'
except NameError as err:
    print("Original name error:", err)
