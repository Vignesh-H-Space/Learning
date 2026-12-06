# Reads raw bytes from a binary file directly into a pre-allocated
# bytearray object using the readinto() method.

import os
import tempfile

path = os.path.join(tempfile.gettempdir(), "pcap_readinto_demo.bin")

with open(path, "wb") as f:
    f.write(bytearray([65, 66, 67, 68]))

data = bytearray(4)
with open(path, "rb") as f:
    count = f.readinto(data)

print("Bytes read:", count)
print("Data:", data)

os.remove(path)
