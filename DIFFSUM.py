# Sum OR Difference
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    line = sys.stdin.readline()
    if not line:
        return
    n1, n2 = map(int, line.split())
    if n1 > n2:
        print(n1 - n2)
    else:
        print(n1 + n2)

if __name__ == '__main__':
    main()