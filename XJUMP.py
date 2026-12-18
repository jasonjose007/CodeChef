# X Jumps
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
    results = []
    
    idx = 1
    for _ in range(T):
        X = int(data[idx])
        Y = int(data[idx+1])
        idx += 2
        
        # Minimum moves: use as many Y-step moves as possible, then fill the rest with 1-step moves.
        moves = (X // Y) + (X % Y)
        results.append(str(moves))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()