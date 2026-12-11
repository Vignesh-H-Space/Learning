# Demonstrates map() accepting a callable with one list or with
# multiple iterables to transform elements lazily.

nums1 = [1, 2, 3]
nums2 = [10, 20, 30]

doubled = list(map(lambda x: x * 2, nums1))
summed = list(map(lambda x, y: x + y, nums1, nums2))

print(doubled)
print(summed)
