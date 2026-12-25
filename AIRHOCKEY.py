# Air Hockey
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms, Constructive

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
        A = int(data[idx])
        B = int(data[idx+1])
        idx += 2
        
        max_score = max(A, B)
        points_needed = 7 - max_score
        results.append(str(points_needed))
        
    print('\n'.join(results))

if __name__ == '__main__':
    solve()