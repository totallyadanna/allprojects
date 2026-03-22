import pgzrun
import random
TITLE = "Shoot The Alien Game!"
WIDTH = 500
HEIGHT = 500

message = ""
alienimage = Actor("alien.png")
def draw():
    screen.clear()
    screen.fill("#B76E79")
    alienimage.draw()
    screen.draw.text(message,(60,0),color = "white")
def on_mouse_down(pos):
    global message
    if alienimage.collidepoint(pos):
        message = "Good Shot!"
        alienimage.x = random.randint(0,500)
        alienimage.y = random.randint(0,500)
    else:
         message = "You missed! :("
pgzrun.go()