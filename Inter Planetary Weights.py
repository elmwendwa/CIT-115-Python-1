# Emanuel Mwendwa

# Planetary Weights

# I liked seeing how chapters one & two tied together. Running it successfully helped
# me understand how input, calculations and output work together.

# I struggled with remembering to match my print statements variable name exact spelling.
# Missing and added letters to variable names caused NameError msgs for me.
# I also forgot to close parenthesis a few times, along with indention errors.

# To format I used format()with "10.2f" for all calculated weights. 10 for the number of
# minimum space character positions and .2f for two decimal places. I had to go back
# and add spaces after the colons inside the shorter labels so all numbers and decimal
# points lined up.

# I learned how to use constants for gravity factors and variables for user input and
# calculated weights.

# I learned to consistantly match variable names exactly with spelling and capitalization
# everytime they're used.

# I learned how to format numbers with a specific width and decimal places so they align.


#Surface Gravity Factor Constants
MERCURY_GRAVITY = 0.38
VENUS_GRAVITY = 0.91
MOON_GRAVITY = 0.165
MARS_GRAVITY = 0.38
JUPITER_GRAVITY = 2.34
SATURN_GRAVITY = 0.93
URANUS_GRAVITY = 0.92
NEPTUNE_GRAVITY = 1.12
PLUTO_GRAVITY = 0.066


#Get user name variable
sNameEM = input("What is your name: ")


#Get user weight variable
fWeightEM = float(input("What is your Earth weight: "))


#Planetary weight calculations
fMercuryWeightEM = fWeightEM * MERCURY_GRAVITY
fVenusWeightEM = fWeightEM * VENUS_GRAVITY
fMoonWeightEM = fWeightEM * MOON_GRAVITY
fMarsWeightEM = fWeightEM * MARS_GRAVITY
fJupiterWeightEM = fWeightEM * JUPITER_GRAVITY
fSaturnWeightEM = fWeightEM * SATURN_GRAVITY
fUranusWeightEM = fWeightEM * URANUS_GRAVITY
fNeptuneWeightEM = fWeightEM * NEPTUNE_GRAVITY
fPlutoWeightEM = fWeightEM * PLUTO_GRAVITY


#Calculated weight output
print(sNameEM,"here are your calculated weights on our Solar System's planets:")
print("Weight on Mercury: ", format(fMercuryWeightEM, "10.2f"))
print("Weight on Venus:   ", format(fVenusWeightEM, "10.2f"))
print("Weight on our Moon:", format(fMoonWeightEM, "10.2f"))
print("Weight on Mars:    ", format(fMarsWeightEM, "10.2f"))
print("Weight on Jupiter: ", format(fJupiterWeightEM, "10.2f"))
print("Weight on Saturn:  ", format(fSaturnWeightEM, "10.2f"))
print("Weight on Uranus:  ", format(fUranusWeightEM, "10.2f"))
print("Weight on Neptune: ", format(fNeptuneWeightEM, "10.2f"))
print("Weight on Pluto:   ", format(fPlutoWeightEM, "10.2f"))

            



