import pgzrun
def draw():
    screen.clear()
    screen.fill("white")
    screen.draw.text("Black",(100,100),color = "black")
    screen.draw.text("Red",(100,250),color = "red")
    screen.draw.text("Orange",(100,400),color = "orange")

    screen.draw.text("Yellow",(350,100),color = "yellow")
    screen.draw.text("Green",(350,250),color = "green")
    screen.draw.text("Blue",(350,400),color = "blue")

    screen.draw.text("Purple",(600,100),color = "purple")
    screen.draw.text("Pink",(600,250),color = "pink")
    screen.draw.text("Brown",(600,400),color = "brown")

pgzrun.go()