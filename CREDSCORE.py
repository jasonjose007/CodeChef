# Credit score
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys


def main():
    input = sys.stdin.readline
    line = input().strip()
    if line:
        X = int(line)
        if X >= 750:
            print("YES")
        else:
            print("NO")


if __name__ == "__main__":
    main()