# Recent contest problems
# Platform: CodeChef
# Difficulty: Easy
# Topics: Data Structures

import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    for _ in range(T):
        N = int(data[idx])
        idx += 1
        
        start38_count = 0
        ltime108_count = 0
        
        for _ in range(N):
            code = data[idx]
            idx += 1
            if code == "START38":
                start38_count += 1
            elif code == "LTIME108":
                ltime108_count += 1
                
        print(f"{start38_count} {ltime108_count}")

if __name__ == '__main__':
    solve()