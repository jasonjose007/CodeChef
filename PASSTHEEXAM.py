# Pass the Exam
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
        idx += 3
        
        total = A + B + C
        if total >= 100 and A >= 10 and B >= 10 and C >= 10:
            out.append("PASS")
        else:
            out.append("FAIL")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()