# Playlist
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
        X = int(data[idx+1])
        idx += 2
        
        # Each full loop consists of 3 songs (A, B, C), each of duration X.
        # Total duration of one loop = 3 * X.
        # Song C is played once per loop.
        # Total complete plays of C = Total time N divided by (3 * X).
        
        total_loops = N // (3 * X)
        out.append(str(total_loops))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()