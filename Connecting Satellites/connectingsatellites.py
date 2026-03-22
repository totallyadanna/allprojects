import pgzrun
import random
import time

TITLE = "Connect The Satellites"
WIDTH = 690
HEIGHT = 410

Satellites = []
NoOfSatellites = 8
nextsatellites = 0
lines = []

def createsatellites():
    for i in range(NoOfSatellites):
        satellite = Actor("satellites.png")
        satellite.pos = random.randint(50,640), random.randint(50,360)
        Satellites.append(satellite)


def draw():
    screen.blit("spacebackground.png", (0,0))
    number = 1
    # draw each satellite from the list one by one using loop
    for i in Satellites:
        # Display the numbers with a +20 so we can see it under
        screen.draw.text(str(number),(i.pos[0],i.pos[1]+20))
        number = number + 1
        i.draw()

    # Draw all the connecting lines stored in list
    for x in lines:
        screen.draw.line(x[0], x[1], color = "red")

def on_mouse_down(pos):
    global nextsatellites, lines
    #if next satellites is then draw lines
    if nextsatellites < NoOfSatellites:
        #from the list every satellite i click should be directly on the satellite
        if Satellites[nextsatellites].collidepoint(pos):
            #make sure clicking in the right order
            if nextsatellites:
                lines.append((Satellites[nextsatellites-1].pos,Satellites[nextsatellites].pos))

            # Move to the required satellite
            nextsatellites += 1
        else:
            # wrong click resets all progress and clears lines
            lines = []
            nextsatellite = 0

# Create all satellite lights at start                
createsatellites()
# Start the game loop
pgzrun.go()