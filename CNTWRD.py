# Counting Words
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys
input = sys.stdin.readline

def solve():
    t_str = input().strip()
    if not t_str:
        return
    t = int(t_str)
    out = []
    for _ in range(t):
        n, m = map(int, input().split())
        out.append(str(n * m))
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()