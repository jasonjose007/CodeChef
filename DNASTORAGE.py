# DNA Storage
# Platform: CodeChef
# Difficulty: Easy
# Topics: Algorithms

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    mapping = {
        '00': 'A',
        '01': 'T',
        '10': 'C',
        '11': 'G'
    }
    
    out = []
    for _ in range(T):
        N = int(data[idx])
        S = data[idx+1]
        idx += 2
        
        encoded = []
        for i in range(0, N, 2):
            encoded.append(mapping[S[i:i+2]])
        out.append("".join(encoded))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()