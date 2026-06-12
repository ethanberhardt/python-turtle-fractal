red = 0
green = 0
blue = 0
pencolour = input()
repeatedFractal = 0

def differentColours():

    global red
    global green
    global blue
    global pencolour
    global repeatedFractal
    
    while True: 
        if pencolour.lower() == "red":
            red = 255
            break

        elif pencolour.lower() == "lime":
            green = 255
            break

        elif pencolour.lower() == "blue":
            blue = 255
            break

        elif pencolour.lower()  == "yellow":
            red, green  = 255, 255
            break

        elif pencolour.lower() == "magenta" or pencolour.lower() == "fuchsia":
            red, blue = 255, 255
            break

        elif pencolour.lower() == "cyan" or pencolour.lower() == "aqua":
            green, blue = 255, 255
            break

        elif pencolour.lower()  == "silver":
            red, blue, green  = 192, 192, 192
            break

        elif pencolour.lower()  == "gray" or pencolour.lower() == "grey":
            red, blue, green  = 128, 128, 128
            break

        elif pencolour.lower()  == "maroon":
            red = 128
            break

        elif pencolour.lower()  == "olive":
            red, green  = 128, 128
            break

        elif pencolour.lower()  == "green":
            green  = 128
            break

        elif pencolour.lower()  == "purple":
            red, blue = 128, 128
            break

        elif pencolour.lower()  == "teal":
            green, blue = 128, 128
            break

        elif pencolour.lower()  == "navy":
            blue = 128
            break

        elif pencolour.lower()  == "dark red": 
            red = 139
            break

        elif pencolour.lower()  == "brown":
            red, green, blue = 165, 42, 42
            break

        elif pencolour.lower()  == "firebrick":
            red, green, blue = 178, 34, 34
            break

        elif pencolour.lower()  == "crimson":
            red, green, blue = 220, 20, 60
            break

        elif pencolour.lower()  == "tomato":
            red, green, blue = 255, 99, 71
            break

        elif pencolour.lower()  == "coral":
            red, green, blue =  255, 127, 80
            break

        elif pencolour.lower()  == "indian red":
            red, green, blue = 205, 92, 92
            break

        elif pencolour.lower()  == "light coral":
            red, green, blue = 240, 128, 128
            break

        elif pencolour.lower()  == "dark salmon": 
            red, green, blue = 233, 150, 122
            break

        elif pencolour.lower()  == "salmon":
            red, green, blue = 250, 128, 114
            break

        elif pencolour.lower()  == "light salmon": 
            red, green, blue = 255, 160, 122
            break

        elif pencolour.lower()  == "orange red":
            red, green = 255, 69
            break

        elif pencolour.lower()  == "dark orange":
            red, green = 255, 140
            break

        elif pencolour.lower()  == "orange":
            red, green = 255, 165
            break

        elif pencolour.lower()  == "gold":
            red, green = 255, 215
            break
            
        elif pencolour.lower()  == "dark golden rod": 
            red, green, blue = 184, 134, 11
            break
            
        elif pencolour.lower()  == "golden rod" or pencolour.lower() == "dark gold":
            red, green, blue = 218, 165, 32
            break
            
        elif pencolour.lower()  == "pale golden rod":
            red, green, blue = 238, 232, 170
            break

        elif pencolour.lower()  == "dark khaki":
            red, green, blue = 189, 183, 107
            break

        elif pencolour.lower()  == "khaki":
            red, green, blue = 240, 230, 140
            break

        elif pencolour.lower()  == "yellow green":
            red, green, blue = 154, 205, 50
            break

        elif pencolour.lower()  == "dark olive green":
            red, green, blue = 85, 107, 47
            break

        elif pencolour.lower()  == "olive drab":
            red, green, blue = 107, 142, 35
            break

        elif pencolour.lower()  == "lawn green":
            red, green = 124, 252
            break

        elif pencolour.lower()  == "chartreuse":
            red, green = 127, 255
            break

        elif pencolour.lower()  == "green yellow":
            red, green, blue = 173, 255, 47
            break

        elif pencolour.lower()  == "dark green":
            green = 100
            break

        elif pencolour.lower()  == "forest green":
            red, green, blue = 34, 139, 34
            break

        elif pencolour.lower()  == "lime green":
            red, green, blue = 50, 205, 50
            break

        elif pencolour.lower()  == "light green":
            red, green, blue = 144, 238, 144
            break

        elif pencolour.lower()  == "pale green":
            red, green, blue = 152, 251, 152
            break

        elif pencolour.lower()  == "dark sea green":
            red, green, blue = 143, 188, 143
            break

        elif pencolour.lower()  == "medium spring green":
            green, blue = 250, 154
            break

        elif pencolour.lower()  == "spring green":
            green, blue = 255, 127
            break

        elif pencolour.lower()  == "sea green":
            red, green, blue = 46, 139, 87
            break

        elif pencolour.lower()  == "medium aqua marine":
            red, green, blue = 102, 205, 170
            break

        elif pencolour.lower()  == "medium sea green":
            red, green, blue = 60, 179, 113
            break

        elif pencolour.lower()  == "light sea green":
            red, green, blue = 32, 178, 170
            break

        elif pencolour.lower()  == "dark slate gray":
            red, green, blue = 47, 79, 79
            break

        elif pencolour.lower()  == "dark cyan":
            green, blue = 128, 128
            break

        elif pencolour.lower()  == "light cyan" or pencolour.lower() == "light aqua":
            red, green, blue = 244, 255, 255
            break

        elif pencolour.lower()  == "dark turquoise":
            green, blue = 206, 209
            break

        elif pencolour.lower()  == "turquoise":
            red, green, blue = 64, 224, 208
            break

        elif pencolour.lower()  == "medium turquoise":
            red, green, blue = 72, 209, 204
            break

        elif pencolour.lower()  == "pale turquoise":
            red, green, blue = 175, 238, 238
            break

        elif pencolour.lower()  == "aqua marine":
            red, green, blue = 127, 255, 212
            break

        elif pencolour.lower()  == "powder blue":
            red, green, blue = 176, 224, 230
            break

        elif pencolour.lower()  == "cadet blue":
            red, green, blue = 95, 158, 160
            break

        elif pencolour.lower()  == "steel blue":
            red, green, blue = 70, 130, 180
            break

        elif pencolour.lower()  == "corn flower blue":
            red, green, blue = 100, 149, 237
            break

        elif pencolour.lower()  == "deep sky blue":
            green, blue = 191, 255
            break

        elif pencolour.lower()  == "dodger blue":
            red, green, blue = 30, 144, 255
            break

        elif pencolour.lower()  == "light blue":
            red, green, blue = 173, 216, 230
            break

        elif pencolour.lower()  == "sky blue":
            red, green, blue = 135, 206, 235
            break

        elif pencolour.lower()  == "light sky blue":
            red, green, blue = 135, 206, 250
            break

        elif pencolour.lower()  == "midnight blue":
            red, green, blue = 25, 25, 112
            break

        elif pencolour.lower()  == "dark blue":
            blue = 139
            break

        elif pencolour.lower()  == "medium blue":
            blue = 205
            break

        elif pencolour.lower()  == "royal blue":
            red, green, blue = 65, 105, 225
            break

        elif pencolour.lower()  == "blue violet":
            red, green, blue = 138, 43, 226
            break

        elif pencolour.lower()  == "indigo":
            red, blue = 75, 130
            break

        elif pencolour.lower()  == "dark slate blue":
            red, green, blue = 72, 61, 139
            break

        elif pencolour.lower()  == "slate blue":
            red, green, blue = 106, 90, 205
            break

        elif pencolour.lower()  == "medium slate blue":
            red, green, blue = 123, 104, 238
            break

        elif pencolour.lower()  == "medium purple":
            red, green, blue = 147, 112, 219
            break

        elif pencolour.lower()  == "dark magenta":
            red, blue = 139, 139
            break

        elif pencolour.lower()  == "dark violet":
            red, blue = 148, 211
            break

        elif pencolour.lower()  == "dark orchid":
            red, green, blue = 153, 50, 204
            break

        elif pencolour.lower()  == "medium orchid":
            red, green, blue = 186, 85, 211
            break

        elif pencolour.lower()  == "thistle":
            red, green, blue = 216, 191, 216
            break

        elif pencolour.lower()  == "plum":
            red, green, blue = 221, 160, 221
            break

        elif pencolour.lower()  == "violet":
            red, green, blue = 238, 130, 238
            break

        elif pencolour.lower()  == "orchid":
            red, green, blue = 218, 112, 214
            break

        elif pencolour.lower()  == "medium violet red":
            red, green, blue = 188, 21, 133
            break

        elif pencolour.lower()  == "pale violet red":
            red, green, blue = 219, 112, 214
            break

        elif pencolour.lower()  == "deep pink":
            red, green, blue = 255, 20, 147
            break

        elif pencolour.lower()  == "hot pink":
            red, green, blue = 255, 105, 180
            break

        elif pencolour.lower()  == "light pink":
            red, green, blue = 255, 182, 193
            break

        elif pencolour.lower()  == "pink":
            red, green, blue = 255, 192, 203
            break

        elif pencolour.lower()  == "antique white":
            red, green, blue = 250, 235, 215 
            break

        elif pencolour.lower()  == "beige":
            red, green, blue = 245, 245, 220
            break

        elif pencolour.lower()  == "bisque":
            red, green, blue = 255, 228, 196
            break

        elif pencolour.lower()  == "blanched almond":
            red, green, blue = 255, 235, 205 
            break

        elif pencolour.lower()  == "wheat":
            red, green, blue = 245, 222, 179
            break

        elif pencolour.lower()  == "lemon chiffon":
            red, green, blue = 255, 250, 205
            break

        elif pencolour.lower()  == "light golden rod yellow":
            red, green, blue = 250, 250, 210
            break

        elif pencolour.lower()  == "light yellow":
            red, green, blue = 255, 255, 224
            break

        elif pencolour.lower()  == "corn silk":
            red, green, blue = 255, 248, 220
            break

        elif pencolour.lower()  == "saddle brown":
            red, green, blue = 139, 69, 19
            break

        elif pencolour.lower()  == "sienna":
            red, green, blue = 160, 82, 45
            break

        elif pencolour.lower()  == "chocolate":
            red, green, blue = 210, 105, 30
            break

        elif pencolour.lower()  == "peru":
            red, green, blue = 205, 133, 63
            break

        elif pencolour.lower()  == "sandy brown":
            red, green, blue = 244, 164, 96
            break

        elif pencolour.lower()  == "burly wood":
            red, green, blue = 222, 184, 135
            break

        elif pencolour.lower()  == "tan":
            red, green, blue = 210, 180, 140
            break

        elif pencolour.lower()  == "rosy brown":
            red, green, blue = 188, 143, 143
            break

        elif pencolour.lower()  == "moccasin":
            red, green, blue = 255, 228, 181
            break

        elif pencolour.lower()  == "navajo white":
            red, green, blue = 255, 222, 173
            break

        elif pencolour.lower()  == "peach puff":
            red, green, blue = 255, 218, 185
            break

        elif pencolour.lower()  == "misty rose":
            red, green, blue = 255, 228, 225
            break

        elif pencolour.lower()  == "lavender blush":
            red, green, blue = 255, 240, 245
            break

        elif pencolour.lower()  == "linen":
            red, green, blue = 255, 240, 230
            break

        elif pencolour.lower()  == "old lace":
            red, green, blue = 255, 245, 230
            break

        elif pencolour.lower()  == "papaya whip":
            red, green, blue = 255, 239, 213
            break

        elif pencolour.lower()  == "sea shell":
            red, green, blue = 255, 245, 238
            break

        elif pencolour.lower()  == "mint cream":
            red, green, blue = 245, 255, 250
            break

        elif pencolour.lower()  == "slate gray" or pencolour.lower() == "slate grey": 
            red, green, blue = 112, 128, 144
            break

        elif pencolour.lower()  == "light slate gray" or pencolour.lower() == "light slate grey":
            red, green, blue = 119, 136, 153
            break

        elif pencolour.lower()  == "light steel blue":
            red, green, blue = 176, 196, 222
            break

        elif pencolour.lower()  == "lavender":
            red, green, blue = 230, 230, 250
            break

        elif pencolour.lower()  == "floral white":
            red, green, blue = 255, 250, 240
            break

        elif pencolour.lower()  == "alice blue":
            red, green, blue = 240, 248, 255
            break

        elif pencolour.lower()  == "ghost white":
            red, green, blue = 248, 248, 255
            break

        elif pencolour.lower()  == "honeydew" or pencolour.lower() == "honey dew":
            red, green, blue = 240, 255, 240
            break

        elif pencolour.lower()  == "ivory":
            red, green, blue = 255, 255, 240
            break

        elif pencolour.lower()  == "azure":
            red, green, blue = 240, 255, 255
            break

        elif pencolour.lower()  == "snow":
            red, green, blue = 255, 250, 250
            break

        elif pencolour.lower()  == "dim gray" or pencolour.lower() == "dim grey": 
            red, green, blue = 105, 105, 105
            break

        elif pencolour.lower()  == "dark gray" or pencolour.lower() == "dark grey":
            red, green, blue = 169, 169, 169
            break

        elif pencolour.lower()  == "light gray" or pencolour.lower() == "light grey":
            red, green, blue = 211, 211, 211
            break

        elif pencolour.lower()  == "gainsboro":
            red, green, blue = 220, 220, 220
            break

        elif pencolour.lower()  == "white smoke":
            red, green, blue = 245, 245, 245 
            break

        elif pencolour.lower()  == "white":
            red, green, blue = 255, 255, 255 
            break

        elif pencolour.lower() == "rainbow":

            print("")
            print("Here is your chance to redefine how many times this Fractal repeats. Do you want a hint to make the Fractal look good?")
            print("Type YES or NO")
            hintOrNot = input()
            print("")
            
            if hintOrNot.lower() != "yes":
                
                print("Okay, whatever you say... Type your number.")
                repeatedFractal = int(input())

            else:
    
                print("Since a regular rainbow has 7 different colours, choose a multiple of 7 (recommended)")
                repeatedFractal = int(input())
            
            break
       
        else:
            print("")
            print("Invalid Input. Try again.\n")
            print("Troubleshooting:")
            print("1) The colour doesn't exist (HTML)")
            print("2) Check your spelling")
            pencolour = str(input())

