'''this module receives two values and returns resistor value '''
def value(colors):
    '''this function accepts two values and returns the resistor value'''
    resistor_colors=["black","brown","red","orange","yellow","green","blue","violet","grey","white"]
    resistor_value=""
    for color in colors[:2]:
        resistor_value+=str(resistor_colors.index(color))
    return int(resistor_value)
    