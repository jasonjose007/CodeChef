# Triangle Checking
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    line = sys.stdin.readline()
    if not line:
        return
    A, B, C = map(int, line.split())
    
    if A + B > C and B + C > A and A + C > B:
        print("Yes")
    else:
        print("No")

if __name__ == '__main__':
    main()