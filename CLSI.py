# Conquer the Fest!!
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    N = int(input_data[0])
    B = int(input_data[1])
    
    if N >= 10 * B:
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()