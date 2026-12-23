# Red Light, Green Light
# Platform: CodeChef
# Difficulty: Easy
# Topics: Data Structures, Arrays, Algorithms, Constructive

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
        K = int(data[idx+1])
        idx += 2
        
        count = 0
        for i in range(N):
            if int(data[idx+i]) > K:
                count += 1
        idx += N
        out.append(str(count))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()