
# sets - groups

drawing = {"Ikenna","Adanna","Renuka","John","Mary","Bob","Samantha","Millie","Julia","Dylan"}
gaming = {"Ikenna","Adanna","Amy","Ruby","Declan","Jack","Jane"}


# get the names of people who like drawing or gaming

print(drawing.union[gaming])

# like both

print(drawing.intersection[gaming])

# like drawing but not gaming

print(drawing.difference[gaming])

#like gaming but not drawing

print(gaming.difference[drawing])