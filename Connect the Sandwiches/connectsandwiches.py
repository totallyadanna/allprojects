import pgzrun
import random
import time

TITLE = "Connect The Sandwiches"
WIDTH = 700
HEIGHT = 400

Sandwich = []
NoOfSandwiches = 5
nextsandwiches = 0
lines = []

def createsandwiches():
    for i in range(NoOfSandwiches):
        sandwich = Actor("sandwich.png")
        sandwich.pos = random.randint(50,640), random.randint(50,360)
        Sandwich.append(sandwich)


def draw():
    screen.blit("kitchen.png", (0,0))
    number = 1
    # draw each sandwich from the list one by one using loop
    for i in Sandwich:
        # Display the numbers with a +20 so we can see it under
        screen.draw.text(str(number),(i.pos[0],i.pos[1]+20))
        number = number + 1
        i.draw()

    # Draw all the connecting lines stored in list
    for x in lines:
        screen.draw.line(x[0], x[1], color = "white")

def on_mouse_down(pos):
    global nextsandwiches, lines
    #if next sandwiches is then draw lines
    if nextsandwiches < NoOfSandwiches:
        #from the list every satellite i click should be directly on the satellite
        if Sandwich[nextsandwiches].collidepoint(pos):
            #make sure clicking in the right order
            if nextsandwiches:
                lines.append((Sandwich[nextsandwiches-1].pos,Sandwich[nextsandwiches].pos))

            # Move to the required satellite
            nextsandwiches += 1
        else:
            # wrong click resets all progress and clears lines
            lines = []
            nextsandwich = 0

# Create all satellite lights at start                
createsandwiches()
# Start the game loop
pgzrun.go()