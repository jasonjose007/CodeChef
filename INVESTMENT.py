# Good Investment or Not
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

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
        idx += 2
        
        if X >= 2 * Y:
            results.append("YES")
        else:
            results.append("NO")
            
    print("\n".join(results))

if __name__ == '__main__':
    main()