# Assignment Due
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    line = sys.stdin.readline()
    if not line:
        return
    parts = line.split()
    if len(parts) < 2:
        return
    
    x = int(parts[0])
    y = int(parts[1])
    
    if x <= y:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()