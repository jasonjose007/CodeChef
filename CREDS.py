# Number of Credits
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
        X = int(data[idx])
        Y = int(data[idx+1])
        Z = int(data[idx+2])
        idx += 3
        
        credits = 4 * X + 2 * Y + 0 * Z
        results.append(str(credits))
        
    print('\n'.join(results))

if __name__ == '__main__':
    main()