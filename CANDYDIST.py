# Candy Distribution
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
        N = int(data[idx])
        M = int(data[idx+1])
        idx += 2
        
        if N % M == 0:
            candies_per_friend = N // M
            if candies_per_friend % 2 == 0:
                out.append("Yes")
            else:
                out.append("No")
        else:
            out.append("No")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()