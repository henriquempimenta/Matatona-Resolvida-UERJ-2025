from collections import defaultdict

if __name__ == '__main__':
    t = int(input())

    for _ in range(t):
        partidas = int(input())

        gols: dict[int, int] = defaultdict(int)
        craques: list[int] = []
        for _ in range(partidas):
            camisas = set(tuple(map(int, input().split()))[1:])
            for c in camisas:
                gols[c] += 1
                if gols[c] == partidas:
                    craques.append(c)

        if len(craques) > 0:    
            craques.sort()
            print(' '.join(map(str, craques)))
        else:
            print(0)
