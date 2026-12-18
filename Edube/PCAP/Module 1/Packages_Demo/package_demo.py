"""package_demo.py - demonstrates importing from the 'extra' package."""

import extra.iota
import extra.good.alpha
from extra.good.best import tau

print(extra.iota.funI())
print(extra.good.alpha.funA())
print(tau.funT())
