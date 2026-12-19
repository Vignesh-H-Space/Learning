"""Step 9: Importing a package directly from a .zip file (extrapack.zip)."""

import os
from sys import path

# Point directly to extrapack.zip in this folder (works from any working dir)
zip_path = os.path.join(os.path.dirname(__file__), "extrapack.zip")
path.insert(0, zip_path)  # insert(0, ...) ensures Python reads from the zip first

import extra.good.best.sigma as sig
import extra.good.alpha as alp
from extra.iota import funI
from extra.good.beta import funB

print("Loaded extra from:", sig.__file__)
print(sig.funS())
print(alp.funA())
print(funI())
print(funB())
