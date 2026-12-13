"""platform() from the platform module.

Signature: platform(aliased=False, terse=False)
- aliased=True (or 1): may show alternative/underlying OS names if available.
- terse=True   (or 1): may return a shorter/briefer string if possible.

Note: Returns a human-readable string (best-effort, varies by OS).
"""

from platform import platform

print("Default (aliased=False, terse=False):", platform())
print("Aliased (aliased=1,     terse=False):", platform(1))
print("Terse   (aliased=0,     terse=1):    ", platform(0, 1))
print("Both    (aliased=True,  terse=True): ", platform(aliased=True, terse=True))
