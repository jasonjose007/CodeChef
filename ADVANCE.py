# Rating Improvement
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms

import sys

def main():
    input = sys.stdin.readline
    t = int(input().strip())
    for _ in range(t):
        x, y = map(int, input().split())
        if x <= y <= x + 200:
            print("YES")
        else:
            print("NO")

if __name__ == '__main__':
    main()