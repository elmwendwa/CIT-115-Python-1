# Emanuel Mwendwa

# Grade Analyzer

# Reflection:

# What I liked building and testing the program one section at a time. Testing and finally getting it
# to work and where my mistakes were.

# What I struggled most with was typeing quickly mixing up curly brackets with parenthesis along with
# getting indention right for else blocks.

# I found and dropped the lowest score by using if which checks weather user wants to drop a score.
# Inside I also used if and elif checks along with else to find the lowest score. Followed by
# subtracting the score, and use the same division line for choices selected.

# I learned how to use raise SystemExit to stop program after showing an error message.

# I learned how to check for both upper and lower case answers so typing Y or N works the same
# as typing y or n.

# I learned Python uses the first condition thats true when i assigned letter grades by checking
# from highest cutoff to the lowest


#Collect person's name and test scores.
sNameEM = input("Name of person that we are calculating the grades for: ")

iTest1EM = int(input("Test 1: "))
iTest2EM = int(input("Test 2: "))
iTest3EM = int(input("Test 3: "))
iTest4EM = int(input("Test 4: "))


#Ask if they wish to drop low score.
sDropLowScoreEM = input ("Do you wish to drop the lowest grade? Y or N: ")


#Check for negative test scores
if iTest1EM < 0:
    print("Test scores must be greater than 0")
    raise SystemExit
elif iTest2EM < 0:
    print("Test scores must be greater than 0")
    raise SystemExit
elif iTest3EM < 0:
    print("Test scores must be greater than 0")
    raise SystemExit
elif iTest4EM < 0:
    print("Test scores must be greater than 0")
    raise SystemExit


#Make sure user enetered Y, y, N, or, n
if sDropLowScoreEM != "Y":
    if sDropLowScoreEM != "y":
       if sDropLowScoreEM != "N":
           if sDropLowScoreEM != "n":
                print("Enter Y or N to Drop the Lowest Grade.")
                raise SystemExit


#Add all four test scores
iTotalEM = iTest1EM + iTest2EM + iTest3EM + iTest4EM

            
#Find the lowest score
if sDropLowScoreEM == "Y" or sDropLowScoreEM == "y":
    if (iTest1EM <= iTest2EM
            and iTest1EM <= iTest3EM
            and iTest1EM <= iTest4EM):
        iLowestEM = iTest1EM
    elif (iTest2EM <= iTest3EM
              and iTest2EM <= iTest4EM):
        iLowestEM = iTest2EM
    elif iTest3EM <= iTest4EM:
        iLowestEM = iTest3EM
    else:
        iLowestEM = iTest4EM

    #Drop one score and count three remaining scores
    iTotalEM = iTotalEM - iLowestEM
    iCountEM = 3
else:
    iCountEM = 4


#Divide total by number of scores
fAverageEM = iTotalEM / iCountEM


#Assign a letter grade based on the average
if fAverageEM >= 97.0:
    sLetterGradeEM = "A+"
elif fAverageEM >= 94.0:
    sLetterGradeEM = "A"
elif fAverageEM >= 90.0:
    sLetterGradeEM = "A-"
elif fAverageEM >= 87.0:
    sLetterGradeEM = "B+"
elif fAverageEM >= 84.0:
    sLetterGradeEM = "B"
elif fAverageEM >= 80.0:
    sLetterGradeEM = "B-"
elif fAverageEM >= 77.0:
    sLetterGradeEM = "C+"
elif fAverageEM >= 74.0:
    sLetterGradeEM = "C"
elif fAverageEM >= 70.0:
    sLetterGradeEM = "C-"
elif fAverageEM >= 67.0:
    sLetterGradeEM = "D+"
elif fAverageEM >= 64.0:
    sLetterGradeEM = "D"
elif fAverageEM >= 60.0:
    sLetterGradeEM = "D-"
else:
    sLetterGradeEM = "F"


#Display average and Grade
print(f"{sNameEM} test average is: {fAverageEM:.1f}")
print(f"Letter Grade for the test is : {sLetterGradeEM}")


    
        

