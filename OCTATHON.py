# October Marathon
# Platform: CodeChef
# Difficulty: Easy
# Topics: 

import sys

def main():
    x = int(sys.stdin.readline().strip())
    if x < 3:
        print("GOLD")
    elif x < 6:
        print("SILVER")
    else:
        print("BRONZE")

if __name__ == '__main__':
    main()