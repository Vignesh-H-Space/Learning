# Demonstrates that calling os.mkdir() on an already-existing
# directory raises a FileExistsError exception.

import os
import tempfile

target_dir = os.path.join(tempfile.gettempdir(), "pcap_mkdir_demo")
os.makedirs(target_dir, exist_ok=True)

try:
    os.mkdir(target_dir)
except FileExistsError as e:
    print("FileExistsError:", e)
finally:
    os.rmdir(target_dir)
