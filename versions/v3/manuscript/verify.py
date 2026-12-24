from itertools import product


def multiply(left, right):
    lower, upper = left
    return ((lower + pow(5, upper, 16) * right[0]) % 16, (upper + right[1]) % 4)


def conjugate(element, subgroup, inverses):
    return frozenset(multiply(multiply(element, member), inverses[element]) for member in subgroup)


def main():
    group = tuple(product(range(16), range(4)))
    identity = (0, 0)
    lower = frozenset(product(range(16), [0]))
    upper = frozenset(product([0], range(4)))
    assert all(multiply(element, identity) == multiply(identity, element) == element for element in group)
    assert all(multiply(multiply(left, middle), right) == multiply(left, multiply(middle, right))
               for left, middle, right in product(group, repeat=3))
    inverses = {element: next(candidate for candidate in group
                             if multiply(element, candidate) == multiply(candidate, element) == identity)
                for element in group}
    assert all(multiply((residue, 0), (0, exponent)) ==
               multiply((0, exponent), (pow(13, exponent, 16) * residue % 16, 0))
               for residue, exponent in group)
    translate = (2, 0)
    intersection = upper & conjugate(translate, upper, inverses)
    parabolics = {conjugate(element, subgroup, inverses) for element in group
                  for subgroup in (frozenset([identity]), lower, upper, frozenset(group))}
    assert intersection == {(0, 0), (0, 2)} and intersection not in parabolics
    assert {frozenset(member[1] for member in subgroup) for subgroup in parabolics} == {
        frozenset([0]), frozenset(range(4))}
    generators = (lower | upper) - {identity}
    for point in upper:
        vertex = multiply(translate, point)
        neighbors = {multiply(vertex, generator) for generator in generators}
        assert neighbors & upper == {point}
        assert all(peer in {multiply(point, generator) for generator in generators}
                   for peer in upper - {point})
    print(f'Group order: {len(group)}; associativity checked on {len(group)**3} triples.')
    print(f'Intersection in (lower, upper) coordinates: {sorted(intersection)}.')
    print(f'Distinct parabolic subgroups: {len(parabolics)}; none equals the intersection.')
    print('The gated projection of the translated upper coset is the entire upper coset.')


def check_lamps():
    # Bit i records the state of lamp i. Odd upper powers interchange them.
    def mul(g, h):
        x, j = g
        y, k = h
        if j % 2:
            y = ((y & 1) << 1) | (y >> 1)
        return x ^ y, (j + k) % 4

    one = (0, 0)
    group = set(product(range(4), repeat=2))
    assert all(mul(one, g) == mul(g, one) == g for g in group)
    assert all(mul(mul(g, h), k) == mul(g, mul(h, k)) for g, h, k in product(group, repeat=3))
    inv = {g: next(h for h in group if mul(g, h) == mul(h, g) == one) for g in group}
    def conj(g, s):
        return frozenset(mul(mul(g, h), inv[g]) for h in s)

    factors = ((1, 0), (2, 0), (0, 1))
    upper = frozenset((0, j) for j in range(4))
    parabolics = set()
    for mask in range(8):
        gens = {g for i, g in enumerate(factors) if mask & (1 << i)}
        s = {one}
        while (t := s | {mul(g, h) for g in s for h in gens}) != s:
            s = t
        parabolics.update(conj(g, s) for g in group)
    target = upper & conj(factors[0], upper)
    assert target == {(0, 0), (0, 2)} and target not in parabolics
    assert all({g[1] for g in s} in ({0}, set(range(4))) for s in parabolics)
    nonparabolic = {p & q for p, q in product(parabolics, repeat=2)} - parabolics
    assert nonparabolic == {target}
    steps = set(factors[:2]) | (upper - {one})
    for point in upper:
        vertex = mul(factors[0], point)
        assert {mul(vertex, step) for step in steps} & upper == {point}
    print(f'Two lamps: order {len(group)}, {len(parabolics)} parabolics, '
          f'one distinct nonparabolic intersection {sorted(target)}.')
    print('Each translated upper vertex has its unique upper neighbor at the same exponent.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
    check_lamps()
