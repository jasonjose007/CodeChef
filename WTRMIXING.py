# Water Mixing
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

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
        A = int(data[idx])
        B = int(data[idx+1])
        X = int(data[idx+2])
        Y = int(data[idx+3])
        idx += 4
        
        if A == B:
            out.append("YES")
        elif B > A:
            needed = B - A
            if X >= needed:
                out.append("YES")
            else:
                out.append("NO")
        else:
            needed = A - B
            if Y >= needed:
                out.append("YES")
            else:
                out.append("NO")
                
    print('\n'.join(out))

if __name__ == '__main__':
    solve()