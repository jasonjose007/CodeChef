# Running Comparison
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
        A = [int(x) for x in data[idx:idx+N]]
        idx += N
        B = [int(x) for x in data[idx:idx+N]]
        idx += N
        
        count = 0
        for i in range(N):
            a = A[i]
            b = B[i]
            # Alice is unhappy if b > 2 * a
            # Bob is unhappy if a > 2 * b
            # Both are happy if neither is unhappy
            if b <= 2 * a and a <= 2 * b:
                count += 1
        out.append(str(count))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()