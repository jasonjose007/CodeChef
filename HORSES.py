# Racing Horses
# Platform: CodeChef
# Difficulty: Medium
# Topics: Algorithms

import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(T):
        N = int(input_data[idx])
        idx += 1
        
        S = [int(input_data[idx + i]) for i in range(N)]
        idx += N
        
        S.sort()
        min_diff = float('inf')
        for i in range(N - 1):
            diff = S[i+1] - S[i]
            if diff < min_diff:
                min_diff = diff
        
        out.append(str(min_diff))
        
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()