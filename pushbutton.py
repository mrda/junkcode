#!/usr/bin/env python

import os
import sys

num_table = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'prs',
    '8': 'tuv',
    '9': 'wxy'
}

let_table = {
    'a': '2',
    'b': '2',
    'c': '2',
    'd': '3',
    'e': '3',
    'f': '3',
    'g': '4',
    'h': '4',
    'i': '4',
    'j': '5',
    'k': '5',
    'l': '5',
    'm': '6',
    'n': '6',
    'o': '6',
    'p': '7',
    'r': '7',
    's': '7',
    't': '8',
    'u': '8',
    'v': '8',
    'w': '9',
    'x': '9',
    'y': '9'
}

def numbers(data):
    strng = ""
    for d in data:
        try:
            strng += "\'" + num_table[d] + "\'"
        except:
            pass
    return strng

def letters(data):
    strng = ""
    for d in data:
        try:
            strng += let_table[d]
        except:
            pass
    return strng



if __name__ == "__main__":
    if (len(sys.argv) == 1):
        pass
    elif sys.argv[1] in ['num', 'numbers']:
        print("Specified number")
        print(f"{sys.argv[2]} becomes {numbers(sys.argv[2])}")
    elif sys.argv[1] in ['let', 'letters']:
        print("Specified letters")
        print(f"{sys.argv[2]} becomes {letters(sys.argv[2])}")

    progname = os.path.basename(__file__)
    sys.exit('Usage: %s [num[bers]|let[ters]] <data>' % progname)
