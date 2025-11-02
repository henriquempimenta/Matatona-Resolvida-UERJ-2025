from math import comb

def tripletSum2n(n: int):
    # triplets which sum is constant equals to n
    visited = set()
    def solver(a: int, b: int, c: int):
        if not (0 <= a <= n and 0 <= b <= n and 0 <= c <= n):
            return

        if (a, b, c) in visited:
            return

        visited.add((a, b, c))
        yield a, b, c
        yield from solver(a - 1, b + 1, c)
        yield from solver(a + 1, b - 1, c)
        yield from solver(a - 1, b, c + 1)
        yield from solver(a + 1, b, c - 1)
        yield from solver(a, b - 1, c + 1)
        yield from solver(a, b + 1, c - 1)
    return solver(n, 0, 0)


def Phi(n: int, x: int, y: int, z: int) -> int:
    if n == 0:
        return 0
    factors = 0
    for a, b, c in tripletSum2n(n):
        if (b + 2*c) % 3 == 0:
            factors += comb(x, a) * comb(y, b) * comb(z, c)
    return Phi(n - 1, x, y, z) + factors


if __name__ == '__main__':
    t = int(input())

    for _ in range(t):
        line = tuple(map(int, input().split()))
        n = line[0]
        x = 0
        y = 0
        z = 0
        for i in line[1:]:
            r = i % 3
            if r == 0:
                x += 1
            elif r == 1:
                y += 1
            else:
                z += 1
        print(Phi(n, x, y, z) % 1000007) 