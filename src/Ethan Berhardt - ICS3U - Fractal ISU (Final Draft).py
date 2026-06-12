# Turtle Fractal Generator
# Grade 11 Computer Science ISU

import turtle 
import math 

print("User Reminder: Before you start this program make sure that you have downloaded the multiColours.py file. Thanks and Enjoy!", "\n")
print("Hello, what's your first name?")
usersName = input()
print("")

print("I made this really cool Fractal,", str(usersName.capitalize()) + ".", "How many times do you want it to repeat?")
repeatedFractal = input()
while True: # Validate numeric input.
    if repeatedFractal.isdigit() == True: break
    else:
        print("")
        print("Invalid input. Please use digits instead of letters.")
        repeatedFractal = input()
repeatedFractal = int(repeatedFractal)
print("")
    
print("How big do you want this fractal to be (Recommended to be 300 - 700 pixels)?")
indDistance = input()
while True: # Makes sure that no letters are used; only digits.
    if indDistance.isdigit() == True: break
    else:
        print("")
        print("Invalid input. Please use digits instead of letters.")
        indDistance = input()
indDistance = int(indDistance)
print("")

print("What colour do you want the background to be?")
backGround = input()
print("")

print("What colour do you want 'your' turtles to be?")
print("Recommendation: Don't choose the same colour as your background!")
print("Bonus: There is a cool rainbow feature that you can explore if you want. Type \'rainbow\'")

################################### Math Code ###################################

def pythagoreanTheoremH(a, b: int) -> float: # Calculate the hypotenuse of a right triangle.
    result = math.sqrt((a**2) + (b**2))
    return result

def pythagoreanTheoremL(a, b: int) -> float: 
    result = math.sqrt((b**2) - (a**2))
    return result
    
hypotenuseOfBigT = pythagoreanTheoremH(indDistance, indDistance) # For accurate coordinates.
LegOfSmallT = pythagoreanTheoremL(hypotenuseOfBigT/2 , indDistance) 

############################### Text to Colours ################################

# Reference:
# https://stackoverflow.com/questions/69234837/access-variable-from-a-different-function-from-another-file

import multiColours 

def colourList():

    global red
    global green
    global blue
    global repeatedFractal
    
    multiColours.differentColours() 
    red = multiColours.red 
    green = multiColours.green 
    blue = multiColours.blue 

    # Rainbow mode may modify the number of fractal iterations.
    if multiColours.pencolour.lower() == "rainbow": 
        repeatedFractal = multiColours.repeatedFractal 
    
colourList() 

pencolour = multiColours.pencolour 
       
#################################### Turtle Code ##################################

# Initialize turtle screen and fractal setup.
wn = turtle.Screen()

wn.title("Turtle Fractal Generator")

Ethan = turtle.Turtle()
Matthew = turtle.Turtle()

Ethan.ht() # Hide turtle cursor.
Matthew.ht()

Ethan.shape("turtle")
Matthew.shape("turtle")

Ethan.speed(9)
Matthew.speed(9)

wn.bgcolor(backGround) # Set the user-selected background colour.

Ethan.pu() # Move without drawing.
Matthew.pu()

Ethan.back(hypotenuseOfBigT / 2) # Center the fractal.
Matthew.back(hypotenuseOfBigT / 2)

Ethan.pd()
Matthew.pd() 

coefficient = 90 # How much the length / coordinates decrease each iteration; the coefficient is divided by 100 in the function.

x = 0 # For the rainbow feature in the upperQuad().
y = 0 # For the rainbow feature in the lowerQuad().

def upperQuad():

    global forUpperQuad # Access and modify the colour values between iterations.
    global x

    if backGround.lower() == "crimson": # Avoid using the same shade of red as the background.
        red_x = "firebrick"
    else: red_x = "crimson"
    
    if pencolour.lower() == "rainbow":
        colourList = [red_x, "dark orange", "gold", "lime green", "dodger blue", "indigo", "medium orchid"]
        Ethan.fillcolor(colourList[x])
        Ethan.pencolor(colourList[x])
        Ethan.begin_fill()
        while True:
            if x == 6: # When x is the last index, restart back to 0.
                x = 0
                break

            if x < 6: # If x is NOT the last index, add one.
                x += 1
                break
        
    else: 
        Ethan.fillcolor(int(forUpperQuad[0]), int(forUpperQuad[1]), int(forUpperQuad[2]))
        Ethan.pencolor(int(forUpperQuad[0]), int(forUpperQuad[1]), int(forUpperQuad[2]))
        Ethan.begin_fill()

    Ethan.goto(0,LegOfSmallT) 
    Ethan.goto(hypotenuseOfBigT/2,0) 
    Ethan.pu()
    Ethan.back(hypotenuseOfBigT)
    Ethan.pd()

    Ethan.end_fill()

    if pencolour.lower() != "rainbow":
        forUpperQuad[0] /= 1.05 # Changes the colours gradually by dividing them by 1.05.
        forUpperQuad[1] /= 1.05
        forUpperQuad[2] /= 1.05
    
def lowerQuad():

    global forLowerQuad # Access and modify the colour values between iterations.
    global y 

    if backGround.lower() == "crimson": # Avoid using the same shade of red as the background.
        red_y = "firebrick"
    else: red_y = "crimson"

    if pencolour.lower() == "rainbow":
        colourList = [red_y, "dark orange", "gold", "lime green", "dodger blue", "indigo", "medium orchid"]
        Matthew.fillcolor(colourList[y])
        Matthew.pencolor(colourList[y])
        Matthew.begin_fill()
        while True: 
            if y == 6:
                y = 0
                break

            if y < 6:
                y += 1
                break
            
    else:
        Matthew.fillcolor(int(forLowerQuad[0]), int(forLowerQuad[1]), int(forLowerQuad[2]))
        Matthew.pencolor(int(forLowerQuad[0]), int(forLowerQuad[1]), int(forLowerQuad[2]))
        Matthew.begin_fill()

    Matthew.goto(0,-LegOfSmallT)
    Matthew.goto(hypotenuseOfBigT/2,0)
    Matthew.pu()
    Matthew.back(hypotenuseOfBigT)
    Matthew.pd()

    Matthew.end_fill()

    if pencolour.lower() != "rainbow":
        forLowerQuad[0] /= 1.05 # Changes the colours gradually by dividing them by 1.05.
        forLowerQuad[1] /= 1.05
        forLowerQuad[2] /= 1.05
    

# Initialize fractal colours
if pencolour.lower() != "rainbow": # Only applies when the rainbow feature has NOT been chosen.

    wn.colormode(255) # Change the colour mode to be based upon RGB values (0–255).

    colourCode = [red, green, blue] 

    forUpperQuad = colourCode 

    forLowerQuad = colourCode 

############################### Running the Turtle ##############################

for iterations in range (repeatedFractal): 
    upperQuad() # Draws the upper quadrilateral.
    lowerQuad() # Draws the lower quadrilateral.
    LegOfSmallT *= coefficient / 100 # This decreases the sides of the "quadrilateral" after every iteration.

print("")
print("Thank you for exploring my Fractal. Hope you have a great day!")
print("If you want to explore more, try different combinations of colours (and test some random HTML colours if you want!).")
