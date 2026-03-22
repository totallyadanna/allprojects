import pgzrun
import random
TITLE = " Catch The Flower!"
WIDTH = 600
HEIGHT = 600

message = ""
points = 0

screen.clear()
backgroundimage = Actor("background - Copy.png")
beeimage = Actor("bumblebee - Copy.png")
flowerimage = Actor("flower.png")
flowerimage.pos = (500, 300)
beeimage.pos = (100, 100)

def draw():
    screen.blit("background - Copy.png", (0,0))
    flowerimage.draw()
    beeimage.draw()
    screen.draw.text(str(points), (25,25), color = "yellow")
    screen.draw.text(str(message), (300,20), color = "white")
    time.sleep(0.5)

def update():
    global points
    global message
    if keyboard.left:
        beeimage.x -= 2
    elif keyboard.right:
        beeimage.x += 2
    elif keyboard.up:
        beeimage.y -= 2
    elif keyboard.down:
        beeimage.y += 2