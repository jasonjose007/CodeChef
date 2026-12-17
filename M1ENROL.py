# MATH1 Enrolment
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    idx = 1
    for _ in range(t):
        x = int(data[idx])
        y = int(data[idx+1])
        idx += 2
        
        if y > x:
            results.append(str(y - x))
        else:
            results.append("0")
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()