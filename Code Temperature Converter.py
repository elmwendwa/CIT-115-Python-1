#Code Temp Converter by Emanuel Mwendwa
#Hungarian Notation/ Ways to name variables fTempEntered sNameCM
#Prompt the user for temperature

fTempCM = float(input("Enter a Temperature"))

sDegreeCM = input("Is the temp F or C?")

#if sDegree is equal F or f? What if this is true?
    #NEsted IF, fTempCM is it greater than 212? If yes then print too high
    #if not greater (5.0/9)*(fTempCM - 32) and print output. Format to 1 decimal

#elif sDegree is equal C or c? If this is true then...
    #Check fTempCM if its greater than 100...if true print cannot be higher than 1
    #If lower than 100 then ((9.0/5.0)*fTempCM + 32)

#else print USER enters in F or C
