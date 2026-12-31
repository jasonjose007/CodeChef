# Fill Candies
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
        K = int(data[idx+1])
        M = int(data[idx+2])
        idx += 3
        
        capacity_per_bag = K * M
        bags = (N + capacity_per_bag - 1) // capacity_per_bag
        out.append(str(bags))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()