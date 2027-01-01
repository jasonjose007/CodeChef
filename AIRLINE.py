# Airline Restrictions
# Platform: CodeChef
# Difficulty: Medium
# Topics: Special, Basic Programming Concepts, Mathematics, Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        A = int(input_data[idx])
        B = int(input_data[idx+1])
        C = int(input_data[idx+2])
        D = int(input_data[idx+3])
        E = int(input_data[idx+4])
        idx += 5
        
        # Check the 3 possible pairs for check-in: (A, B), (A, C), (B, C)
        # and the remaining bag for carry-on: C, B, A respectively.
        cond1 = (A + B <= D) and (C <= E)
        cond2 = (A + C <= D) and (B <= E)
        cond3 = (B + C <= D) and (A <= E)
        
        if cond1 or cond2 or cond3:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()