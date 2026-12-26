# Dominant Army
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
        Na = int(data[idx])
        Nb = int(data[idx+1])
        Nc = int(data[idx+2])
        idx += 3
        
        if Na > Nb + Nc or Nb > Na + Nc or Nc > Na + Nb:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()