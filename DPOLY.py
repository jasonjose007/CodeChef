# Degree of Polynomial
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Algorithms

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
        A = [int(data[idx + i]) for i in range(N)]
        idx += N
        
        degree = 0
        for i in range(N):
            if A[i] != 0:
                degree = i
        out.append(str(degree))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()