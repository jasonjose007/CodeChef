# Complementary Strand in a DNA
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    
    complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    
    out = []
    for _ in range(t):
        n = int(data[idx])
        s = data[idx+1]
        idx += 2
        
        comp_strand = "".join(complement[char] for char in s)
        out.append(comp_strand)
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()