# Lazy Chef
# Platform: CodeChef
# Difficulty: Easy
# Topics: Special, Basic Programming Concepts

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
        x = int(data[idx])
        m = int(data[idx+1])
        d = int(data[idx+2])
        idx += 3
        
        ans = min(x * m, x + d)
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()