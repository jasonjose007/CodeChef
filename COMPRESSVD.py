# Compress the Video
# Platform: CodeChef
# Difficulty: Easy
# Topics: Data Structures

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
        A = data[idx : idx + N]
        idx += N
        
        if N == 0:
            out.append("0")
            continue
            
        count = 1
        for i in range(1, N):
            if A[i] != A[i - 1]:
                count += 1
        out.append(str(count))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()