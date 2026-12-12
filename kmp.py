#!/usr/bin/python3
#
# kmp-search.py - Knuth-Morris-Pratt search algorithm
#
# Copyright (C) 2021 Michael Davies (michael@the-davies.net)
#
# e.g. $ ./kmp.py "ABCDABD" "ABC ABCDAB ABCDABCDABDE"
#
# This program is free software; you can redistribute it and/or
# modify it under the terms of the GNU General Public License as
# published by the Free Software Foundation; either version 2 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
# General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA
# 02111-1307, USA.
#

import sys



def build_table(word):

    longest_previous_suffix = 0
    table = [0] = 0
    i = 0
    word_arr = [c for c in word]

    while pos < len(word_arr):
        if word_arr[pos] == word_arr[cnd]:
            table.append(table[cnd])
        else:
            table.append(cnd)
            while cnd >= 0 and word_arr[pos] != word_arr[cnd]:
                cnd = word_arr[cnd]
        pos = pos + 1
        cnd = cnd + 1
    table.append(cnd)


def kmp(word, text):
    print("Looking for string: '" + word + "'")
    print("Looking in text: '" + text + "'")

    result = []
    j = 0
    k = 0

    print("Building table = " + str(build_table(word)))

    return "153"


def test_kmp():

    return_string = "kmp '{}' '{}' returned '{}' {}"

    word = "ABCDABD"
    text = "ABC ABCDAB ABCDABCDABDE"
    result = kmp(word, text)
    if result == "15":
        print(return_string.format(word, text, result, "which is CORRECT"))
    else:
        print(return_string.format(word, text, result, "which is INCORRECT"))

if __name__ == '__main__':
    # Two modes of operation.
    # a) You either provide a word to look for, and a string to be searched, or
    # b) You provide nothing and the very simple test suite runs
    if len(sys.argv) == 1:
        test_kmp()
    elif len(sys.argv) == 3:
        print(kmp(sys.argv[1], sys.argv[2]))
    else:
        print("Wrong number of params: " + str(sys.argv))
        sys.exit(1)
