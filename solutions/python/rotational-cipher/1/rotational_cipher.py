'''this module is designed to calculate rotational cipher'''

def rotate(text, key):
    '''in this function we use the text and key input to rotate each letter based on the key'''
    result = ""
    for char in text:
        if char.isalpha():
            "choose the base based on if the letter is lowercase or uppercase"
            base = ord('A') if char.isupper() else ord('a')
            "minus the letter's numerical value from the base and then add the shift and the divide to 26 so it becomes circular so even z has a letter to assign"
            shifted = (ord(char) - base + key) % 26
            "turn the numerical value to char"
            result += chr(base + shifted)
        else:
            "return other charcters as it is"
            result += char

    return result
