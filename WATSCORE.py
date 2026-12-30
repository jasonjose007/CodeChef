# That Is My Score!
# Platform: CodeChef
# Difficulty: Medium
# Topics: Data Structures, Algorithms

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
        idx += 1
        
        max_scores = {p: 0 for p in range(1, 9)}
        
        for _ in range(N):
            p = int(data[idx])
            s = int(data[idx+1])
            idx += 2
            
            if 1 <= p <= 8:
                if s > max_scores[p]:
                    max_scores[p] = s
                    
        total_score = sum(max_scores.values())
        out.append(str(total_score))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()