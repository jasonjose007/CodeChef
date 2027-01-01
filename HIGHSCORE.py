# Score High
# Platform: CodeChef
# Difficulty: Easy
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
        NA = int(data[idx])
        NB = int(data[idx+1])
        NC = int(data[idx+2])
        ND = int(data[idx+3])
        idx += 4
        
        max_marks = max(NA, NB, NC, ND)
        out.append(str(max_marks))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()