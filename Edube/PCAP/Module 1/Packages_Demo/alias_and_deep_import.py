"""Step 8: Deep subpackage imports and aliasing with 'as'."""

# Full qualified path vs. 'from ... import ...'
import extra.good.best.sigma
from extra.good.best.tau import funT

print(extra.good.best.sigma.funS())
print(funT())

# Aliasing with 'as' for shorter, cleaner calls
import extra.good.best.sigma as sig
import extra.good.alpha as alp

print(sig.funS())
print(alp.funA())
