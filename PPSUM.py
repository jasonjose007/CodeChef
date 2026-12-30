# Puppy and Sum
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts, Mathematics, Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    for _ in range(T):
        D = int(input_data[idx])
        N = int(input_data[idx+1])
        idx += 2
        
        current = N
        for _ in range(D):
            current = current * (current + 1) // 2
            
        print(current)

if __name__ == '__main__':
    solve()