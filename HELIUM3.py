# Chef and NextGen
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
        
        total_power_needed = A * B
        total_power_available = X * Y
        
        if total_power_available >= total_power_needed:
            out.append("Yes")
        else:
            out.append("No")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()