def arvores(i: int, arvs: tuple[tuple[int, int], ...], cie: tuple[int, int], csd: tuple[int, int]) -> int:
    if i == len(arvs):
        return (csd[0] - cie[0]) * (csd[1] - cie[1])

    pt = arvs[i] # ponto atual
    if pt[0] < cie[0] or pt[0] > csd[0] or pt[1] < cie[1] or pt[1] > csd[1]: # Verifica se o ponto está fora do retângulo
        return arvores(i + 1, arvs, cie, csd)

    # corte horizontal superior
    chs = arvores(i + 1, arvs, (cie[0], pt[1]), csd)
    # corte horizontal inferior
    chi = arvores(i + 1, arvs, cie, (csd[0], pt[1]))
    # corte vertical direito
    cvd = arvores(i + 1, arvs, (pt[0], cie[1]), csd)
    # corte vertical esquerdo
    cve = arvores(i + 1, arvs, cie, (pt[0], csd[1]))
    return max(chs, chi, cve, cvd)

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        line = tuple(map(int, input().split()))
        cie, csd = line[0:2], line[2:4]
        arvs = tuple(line[i:i+2] for i in range(4,10,2))
        print(arvores(0, arvs, cie, csd)) # type: ignore