# Shows that filter(function, iterable) returns an iterator
# containing only elements for which the predicate returns True.

data = [1, 2, 3, 4, 5, 6]
evens_iter = filter(lambda x: x % 2 == 0, data)

print(type(evens_iter))
print(list(evens_iter))
