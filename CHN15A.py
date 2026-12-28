# Mutated Minions
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics, Modular Arithmetic, Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    for _ in range(T):
        N = int(input_data[idx])
        K = int(input_data[idx+1])
        idx += 2
        
        count = 0
        for _ in range(N):
            val = int(input_data[idx])
            if (val + K) % 7 == 0:
                count += 1
            idx += 1
            
        print(count)

if __name__ == '__main__':
    solve()