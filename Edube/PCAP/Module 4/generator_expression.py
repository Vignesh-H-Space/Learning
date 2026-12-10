# Contrasts a list comprehension in square brackets [] with a
# generator expression in round brackets ().

list_comp = [x * 2 for x in range(4)]
gen_expr = (x * 2 for x in range(4))

print(list_comp)
for val in gen_expr:
    print(val, end=' ')
print()
