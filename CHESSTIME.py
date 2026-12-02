# Chess Time
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys


def main():
    input = sys.stdin.readline
    line = input()
    if not line:
        return
    T = int(line.strip())
    for _ in range(T):
        N = int(input().strip())
        print(N * 3)


if __name__ == "__main__":
    main()