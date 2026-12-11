# Demonstrates the two mutually exclusive file open modes—binary ('rb'/'wb')
# and text ('rt')—using a temporary file.

import os
import tempfile

path = os.path.join(tempfile.gettempdir(), "pcap_mode_demo.bin")

with open(path, "wb") as f:
    f.write(b"Hello")

with open(path, "rb") as f:
    print("Binary:", f.read())

with open(path, "rt", encoding="utf-8") as f:
    print("Text:", f.read())

os.remove(path)
