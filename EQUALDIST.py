# Equal Distribution
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input = sys.stdin.readline
    t = int(input().strip())
    for _ in range(t):
        a, b = map(int, input().split())
        if (a + b) % 2 == 0:
            print("YES")
        else:
            print("NO")

if __name__ == '__main__':
    main()