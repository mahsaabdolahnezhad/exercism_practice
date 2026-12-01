'''in this module we are developing a function to check if a sentence is a pangram.'''
import string

def is_pangram(sentence):
    '''checking if the letter in the alphabet are a subset to the sentence.'''
    alphabet = set(string.ascii_lowercase)
    letters = set(sentence.lower())

    return alphabet.issubset(letters)
