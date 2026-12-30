# Advitiya
# Platform: CodeChef
# Difficulty: Easy
# Topics: Basic Programming Concepts

import sys

def main():
    try:
        line = sys.stdin.readline()
        if not line:
            return
        N = int(line.strip())
        if N in (16, 17, 18):
            print("ADVITIYA")
        else:
            print("WAITING FOR ADVITIYA")
    except ValueError:
        pass

if __name__ == '__main__':
    main()