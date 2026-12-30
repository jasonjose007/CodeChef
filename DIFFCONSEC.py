# Different Consecutive Characters 
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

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
        S = data[idx+1]
        idx += 2
        
        ans = 0
        for i in range(N - 1):
            if S[i] == S[i+1]:
                ans += 1
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()