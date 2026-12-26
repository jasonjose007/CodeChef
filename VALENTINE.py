# Valentine is Coming
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.readline
    t = int(input())
    for _ in range(t):
        x, y = map(int, input().split())
        print(x // y)

if __name__ == '__main__':
    solve()