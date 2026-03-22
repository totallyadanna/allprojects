# Defining The Items
florist = {"aloe":"£3","pothos":"£11","calatheas":"£15","dracaena":"£67","anthurium":"£5.47"}
print(florist)

# Counting Items
print(len(florist))
 
# Adding Items
florist["tillandsia"] = "£5"
print(florist)

# Deleting Items
del florist ["pothos"]
print(florist)

# Changing Values
florist["dracaena"] = "£67"
print(florist)

# Print Keys Only
print(florist.keys())

# Print Values Only
print(florist.values())

# Print All
print(florist.items())

# Using For The Loop
for i in florist.values():
    print (i)

for x in florist.keys():
    print (x)
    
for a in florist.items():
    print (a)