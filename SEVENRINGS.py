# 7 Rings
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics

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
        X = int(data[idx+1])
        idx += 2
        
        bill = N * X
        s = str(bill)
        
        # A valid phone number consists of 5 digits with no leading zeros.
        # This means the length of the string representation must be exactly 5,
        # and the first character cannot be '0' (though length 5 ensures no leading zero anyway).
        if len(s) == 5:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()