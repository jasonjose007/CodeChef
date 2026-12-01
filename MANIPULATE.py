# Ezio and Guards
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys


def main():
    input = sys.stdin.readline
    T_str = input()
    if not T_str:
        return
    T = int(T_str)
    for _ in range(T):
        X, Y = map(int, input().split())
        if X >= Y:
            print("YES")
        else:
            print("NO")


if __name__ == "__main__":
    main()