# Chef and Two Strings
# Platform: CodeChef
# Difficulty: Medium
# Topics: Data Structures, Algorithms, Constructive

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        s1 = data[idx]
        s2 = data[idx+1]
        idx += 2
        
        min_diff = 0
        max_diff = 0
        
        for c1, c2 in zip(s1, s2):
            if c1 == '?' or c2 == '?':
                max_diff += 1
            elif c1 != c2:
                min_diff += 1
                max_diff += 1
                
        out.append(f"{min_diff} {max_diff}")
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()