# AC Please
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    line = sys.stdin.readline()
    if not line:
        return
    T = int(line.strip())
    if T > 30:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()