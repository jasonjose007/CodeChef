# TV Discount
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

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
        C = int(data[idx+2])
        D = int(data[idx+3])
        idx += 4
        
        price1 = A - C
        price2 = B - D
        
        if price1 < price2:
            out.append("First")
        elif price2 < price1:
            out.append("Second")
        else:
            out.append("Any")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()