#!/usr/bin/env python3

# number of tree levels
num_levels = 3
# height of a levels (in lines of text)
height_levels = 4
# base character that builds a tree 
char = 'A'

def create_tree(height_lev, num_lev, char):
    """Creates an ascii x-mas tree with a specified number of levels and height of those levels."""
    for i in range(num_lev):
        for j in range(height_lev):
            print(" " * (height_lev + (num_lev - i) - j) + (2 * (i + j) + 1) * char)

def main():
    create_tree(height_levels, num_levels, char)

if __name__ == "__main__":
    main()