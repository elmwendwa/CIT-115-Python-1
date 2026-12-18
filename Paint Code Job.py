#Emanuel Mwendwa

#Paint Job Estimator

#What I liked most about this assignment was tieing everything together to form specific
    #task and creating a text file automatically. 

#With this assignment I struggled most with indention , calling functions correctly, and
    #matching variable spelling throughout the assignment

#A function is a block of code that performs specific task they are created by using def
    #than call its name to use it. Functions can also turn info into calculated values.

#You should code function to save time and minimize errors, so you can reuse codes
    #without having to keep writing out

#Functions also help keep work orginized and or find and correct mistakes






import math

#Collect and validate positve numbers
def getFloatInput(sPromptEM):
    while True:
        try:
            fValueEM = float(input(sPromptEM))


            if fValueEM > 0:
                return fValueEM

            print("Input must be a positive numeric value.")


        except ValueError:
            print("Input must be a positive numeric value.")


#calculate number of gallons needed

def getGallonsOfPaint(fWallSpaceEM, fPaintPerGallonEM):
    iGallonsEM = math.ceil(fWallSpaceEM / fPaintPerGallonEM)
    return iGallonsEM

#Calculate labor hours
def getLaborHours(fLaborHoursPerGallonEM, iGallonsEM):
    fLaborHoursEM = fLaborHoursPerGallonEM * iGallonsEM
    return fLaborHoursEM


#calculate labor cost
def getLaborCost(fLaborHoursEM, fLaborChargeEM):
    fLaborCostEM = fLaborHoursEM * fLaborChargeEM
    return fLaborCostEM


#Calculate paint cost
def getPaintCost(iGallonsEM, fPaintPriceEM):
    fPaintCostEM = iGallonsEM * fPaintPriceEM
    return fPaintCostEM


#Calculate sales tax by state
def getSalesTax(sStateEM):
    if sStateEM.upper() == "CT":
        return 0.06
    elif sStateEM.upper() == "MA":
        return 0.0625
    elif sStateEM.upper() == "ME":
        return 0.085
    elif sStateEM.upper() == "RI":
        return 0.07
    elif sStateEM.upper() == "VT":
        return 0.06
    else:
        return 0.0


#Formatted paint job estimate
def showCostEstimate(iGallonsEM, fLaborHoursEM, fPaintCostEM,
                     fLaborCostEM, fSalesTaxEM, fTotalCostEM, sLastNameEM):

    print("Gallons of paint:", iGallonsEM)
    
    print(f"Hours of Labor: {fLaborHoursEM:.1f}")
    
    print(f"Paint charges: ${fPaintCostEM:,.2f}")
    
    print(f"Labor charges: ${fLaborCostEM:,.2f}")
    
    print(f"tax: ${fSalesTaxEM:,.2f}")
    
    print(f"Total cost: ${fTotalCostEM:,.2f}")

    #Create and write estimate to text file.
    sFileNameEM = sLastNameEM + "_PaintJobOutput.txt"
    outFileEM = open(sFileNameEM, "w")


    outFileEM.write(f"Gallons of paint: {iGallonsEM}\n")
    outFileEM.write(f"Hours of labor: {fLaborHoursEM:.1f}\n")
    outFileEM.write(f"Paint charges: ${fPaintCostEM:,.2f}\n")
    outFileEM.write(f"Labor charges: ${fLaborCostEM:,.2f}\n")
    outFileEM.write(f"Tax: ${fSalesTaxEM:,.2f}\n")
    outFileEM.write(f"Total cost: ${fTotalCostEM:,.2f}\n")


    outFileEM.close()


    print(f"File: {sFileNameEM} was created.")



def main():
    print("Paint Job Estimator")


    #Collect job information

    fWallSpaceEM = getFloatInput("Enter wall space in square feet: ")

    fPaintPriceEM = getFloatInput("Enter paint price per gallon: ")

    fPaintPerGallonEM = getFloatInput("Enter feet per gallon: ")

    fLaborHoursPerGallonEM = getFloatInput ("How many labor hours per gallon: ")

    fLaborChargeEM = getFloatInput("Labor charge per hour: ")


    sStateEM = input("State job is in: ")

    sLastNameEM = input("Customer Last Name: ")


    #Calculate gallons of paint for job
    iGallonsEM = getGallonsOfPaint(fWallSpaceEM, fPaintPerGallonEM)


    #Calculate labor hours and costs
    fLaborHoursEM = getLaborHours(fLaborHoursPerGallonEM, iGallonsEM)
    fLaborCostEM = getLaborCost(fLaborHoursEM, fLaborChargeEM)
    fPaintCostEM = getPaintCost(iGallonsEM, fPaintPriceEM)


    #Calculate sales tax and total cost
    fTaxRateEM = getSalesTax(sStateEM)
    fSalesTaxEM = (fPaintCostEM + fLaborCostEM) * fTaxRateEM
    fTotalCostEM = fPaintCostEM + fLaborCostEM + fSalesTaxEM


    #Complete estimate
    showCostEstimate(iGallonsEM, fLaborHoursEM, fPaintCostEM,
                     fLaborCostEM, fSalesTaxEM, fTotalCostEM, sLastNameEM)



main()    
