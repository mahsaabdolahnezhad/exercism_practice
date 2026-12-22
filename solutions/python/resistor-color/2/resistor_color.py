'''in this module we receive the color code based on the color of the resistor band'''

def color_code(color):
    '''we return the index of the colors fuction where every index corresponds to the resistor band color'''
    return colors().index(color)


def colors():
    '''list of resistor colors and their number'''
    resistor_colors = ["black","brown","red","orange","yellow","green","blue","violet","grey","white"]
    return resistor_colors
