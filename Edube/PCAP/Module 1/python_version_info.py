
from platform import python_implementation, python_version_tuple, python_version

print("Implementation:", python_implementation())
print("Version string:", python_version())

version_parts = python_version_tuple()
print("Version tuple :", version_parts)

# Iterating over the tuple (just like the Edube PCAP example)
for part in python_version_tuple():
    print(part)

# Unpacking the tuple into major, minor, patch
major, minor, patch = python_version_tuple()
print(f"Major: {major}, Minor: {minor}, Patch: {patch}")
