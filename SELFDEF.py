# Self Defence Training
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        N = int(data[idx])
        idx += 1
        count = 0
        for _ in range(N):
            age = int(data[idx])
            idx += 1
            if 10 <= age <= 60:
                count += 1
        out.append(str(count))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()