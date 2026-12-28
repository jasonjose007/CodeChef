# Uncle Johny
# Platform: CodeChef
# Difficulty: Medium
# Topics: Algorithms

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
        
        K = int(data[idx])
        idx += 1
        
        uncle_johny_length = A[K - 1]
        
        A.sort()
        
        for i in range(N):
            if A[i] == uncle_johny_length:
                out.append(str(i + 1))
                break
                
    print('\n'.join(out))

if __name__ == '__main__':
    solve()