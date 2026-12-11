# The Teleporting Experiment
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)
    T_str = next(iterator, None)
    if T_str is None:
        return
    T = int(T_str)

    out = []
    for _ in range(T):
        N = int(next(iterator))
        M = int(next(iterator))

        # Skip the coordinates of the N + M points (each point has x and y)
        for _ in range(2 * (N + M)):
            next(iterator)

        ans = N * (N - 1) * M * (M - 1) // 2
        out.append(str(ans))

    print("\n".join(out))


if __name__ == "__main__":
    solve()