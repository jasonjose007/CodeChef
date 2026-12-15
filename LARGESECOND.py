# Largest and Second Largest
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, CPP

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
        A = set()
        for _ in range(N):
            A.add(int(data[idx]))
            idx += 1
        
        distinct_elements = sorted(list(A))
        ans = distinct_elements[-1] + distinct_elements[-2]
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()