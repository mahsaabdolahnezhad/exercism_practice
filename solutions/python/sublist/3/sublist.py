"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 1
SUPERLIST = 2
EQUAL = 3
UNEQUAL = 4


def is_sublist(one, two):
    '''using slicing the first string from different starting position with length of string two to see if list one is a superlist or if list two is a sublist'''
    for num in range(len(one) - len(two) + 1):
        #if empty or we found a sublist or superlist
        if not two or two == one[num : num + len(two)]:
            return True
    return False


def sublist(list_one, list_two):
    '''we are checking to see if list are equal , unequal , subset or superlist'''

    if list_one == list_two:
        return 3
    if is_sublist(list_one , list_two):
        return 2
    if is_sublist(list_two, list_one):
        return 1
    return 4


    
