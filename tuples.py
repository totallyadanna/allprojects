
colors = ("red","yellow","black", "blue","green", "white")

print(colors)
print(type(colors))

# tuples are read-only

for i in colors:
    print(i)

length=len(colors)
print(length)

#shows the colour as yellow
print(colors[1])

#shows the colour as red
print(colors[0])

# shows the first 3 colors
print(colors[0:3])

#blue to white
print(colors[3:7])