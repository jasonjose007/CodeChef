# The Game Of Stacks
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys


def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    it = iter(input_data)
    T = int(next(it))

    out = []
    for _ in range(T):
        N = int(next(it))
        K = int(next(it))
        X = [int(next(it)) for _ in range(N)]

        max_val = max(X) if X else 0
        max_bits = max_val.bit_length()

        bound_to_lose = True
        for b in range(max_bits + 1):
            count = sum((x >> b) & 1 for x in X)
            if count % K != 0:
                bound_to_lose = False
                break

        if bound_to_lose:
            out.append("Not Play")
        else:
            out.append("Play")

    print("\n".join(out))


if __name__ == "__main__":
    main()