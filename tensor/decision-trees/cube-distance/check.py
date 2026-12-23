"""Endpoint comparisons in the distance bound, by integer arithmetic."""
assert 3**12 > 2**19  # C < 10/3
assert 2**15 * 3**3 > 7**7  # f_2(d) > psi(d) at 3/4
a, b = 7**7, 3**3 * 2**14  # 4 psi(3/4) = log2(a/b)
assert a**10 < 2**9 * b**10
assert a**250000 > 2**224149 * b**250000
assert 3*101 > 199 and 4*101 < 3*199
print("C < 10/3, endpoint gap positive, 0.224149 < psi(3/4) < 9/40")
