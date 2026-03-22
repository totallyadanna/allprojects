import pgzrun
import random
TITLE = "Shoot The Asteroid Game!"
WIDTH = 600
HEIGHT = 600

message = ""
asteroidimage = Actor("asteroid.png")
def draw():
    screen.clear()
    screen.fill("#B76E79")
    asteroidimage.draw()
    screen.draw.text(message,(60,0),color = "white")
def on_mouse_down(pos):
    global message
    if asteroidimage.collidepoint(pos):
        message = "Nice Shot!"
        asteroidimage.x = random.randint(0,500)
        asteroidimage.y = random.randint(0,500)
    else:
         message = "You didn't shoot the asteroid!"
pgzrun.go()