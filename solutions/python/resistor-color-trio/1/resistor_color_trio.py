'''in this module we try to implement resistor color conversion'''
def label(colors):
    '''in this function we take the colors and turn them to resistor number and also do conversion'''
    resistor_colors=["black","brown","red","orange","yellow","green","blue","violet","grey","white"]
    resistor_value=""
    for color in colors[:2]:
        resistor_value+=str(resistor_colors.index(color))
    resistor_value=int(resistor_value)* 10**resistor_colors.index(colors[2])
    if resistor_value < 1000:
        return str(resistor_value) +" ohms"
    elif resistor_value<1000000:
        return f"{resistor_value/1000:g} kiloohms"
    elif resistor_value<1000000000:
        return f"{resistor_value/1000000:g} megaohms"
    return f"{resistor_value/1000000000:g} gigaohms" 
