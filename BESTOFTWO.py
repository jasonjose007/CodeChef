# Best of Two
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys


def main():
    input = sys.stdin.readline
    T = int(input())
    for _ in range(T):
        X, Y = map(int, input().split())
        print(max(X, Y))


if __name__ == "__main__":
    main()