# Time Machine
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    x = int(sys.stdin.readline().strip())
    if 2050 - x <= 25:
        print("Yes")
    else:
        print("No")

if __name__ == '__main__':
    main()