"""Compute the bottom Mobius values from the original directed edges."""
from functools import cache
from itertools import groupby


@cache
def paths(n):
    if not n:
        return [""]
    return ["U"+p+"D"+q for i in range(n) for p in paths(i) for q in paths(n-1-i)]


def covers(path):
    for i, step in enumerate(path):
        if step == "D":
            for k in range(1, (len(path)-i)//2+1):
                pyramid = "U"*k+"D"*k
                if path.startswith(pyramid, i+1):
                    yield path[:i] + pyramid + "D" + path[i+1+2*k:]


def check(n):
    words = sorted(paths(n))
    index = {w: i for i, w in enumerate(words)}
    below = [0] * len(words)
    nonzero = []
    for i, word in enumerate(words):
        value = 1 if i == 0 else -sum(v for j, v in nonzero if below[i] & (1 << j))
        runs = [len(list(group)) for _, group in groupby(word)]
        pure = runs[::2] == runs[1::2]
        assert value == ((-1)**(n-len(runs)//2) if pure else 0), word
        if value:
            nonzero.append((i, value))
        for other in covers(word):
            assert index[other] > i
            below[index[other]] |= below[i] | (1 << i)
    assert len(nonzero) == 2**(n-1)
    return len(words)


if __name__ == "__main__":
    print("Checked the defining recurrence on", sum(check(n) for n in range(1, 10)), "paths")
