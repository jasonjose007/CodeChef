# Chef and Wire Frames
# Platform: CodeChef
# Difficulty: Easy
# Topics: Mathematics

import sys

def main():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    T = int(data[0])
    results = []
    
    idx = 1
    for _ in range(T):
        N = int(data[idx])
        M = int(data[idx+1])
        X = int(data[idx+2])
        idx += 3
        
        perimeter = 2 * (N + M)
        cost = perimeter * X
        results.append(str(cost))
        
    print('\n'.join(results))

if __name__ == '__main__':
    main()