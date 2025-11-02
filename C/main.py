if __name__ == '__main__':
    t = int(input())

    for _ in range(t):
        L, D, H = tuple(map(int, input().split()))
        T = L + D
        hip = L
        cAd = T - H
        cOp = (hip ** 2 - cAd ** 2) ** 0.5
        print(f'{cOp:.1f}')