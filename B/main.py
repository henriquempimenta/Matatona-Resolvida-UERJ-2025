class Cache:
    def __init__(self, func):
        self.__func = func
        self.__cache = dict()
    
    def __call__(self, *args):
        if (res := self.__cache.get(args)) is not None:
            return res
        self.__cache[args] = self.__func(*args)
        return self.__cache[args]

@Cache
def T(n: int) -> int:
    if n == 0:
        return 0
    return T(n // 3) + (n % 3)

if __name__ == '__main__':
    t = int(input())

    for _ in range(t):
        n = int(input())
        print(T(n))