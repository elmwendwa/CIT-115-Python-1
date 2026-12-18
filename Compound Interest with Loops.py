#Emanuel Mwendwa

#Compound Interest with Loops Project

#November 15, 2026



#Ask for deposit
while True:
    try:
        fDeposit = float(input("What is the Original Deposit (positive value): "))

        if fDeposit > 0:
            break

        print("Input must be a positive numeric value.")
    except ValueError:
        print("Input must be a positive numeric value.")


#Ask for annual interest rate
while True:
    try:
        fInterestRate = float(input("What is the Interest Rate (positive value): "))

        if fInterestRate > 0:
            break

        print("Input must be a positive numeric value.")
    except ValueError:
        print("Input must be a positive numeric value.")


#Ask for number of months
while True:
    try:
        iNumberOfMonths = int(input("What is the Number of Months (positive value): "))

        if iNumberOfMonths > 0:
                    break

        print("Input must be a postive whole number.")
    except ValueError:
        print("Input must be a positive whole number.")


#Ask for savings goal
while True:
    try:
        fGoal = float(input("What is the Goal Amount (positive value): "))

        if fGoal >= 0:
            break

        print("Input must be a positive whole number.")
    except ValueError:
        print("Input must be a positive whole number.")


#Convert APR to decimal rate.
fAnnualRate = fInterestRate / 100
fMonthlyRate = fAnnualRate / 12


#Original deposit with added monthly interest
fBalance = fDeposit

for iMonth in range(1, iNumberOfMonths + 1):
    fMonthlyInterest = fBalance * fMonthlyRate
    fBalance = fBalance + fMonthlyInterest
    print(f"Month: {iMonth:2}  Account Balance is: $ {fBalance:,.2f}")


#Start
fGoalBalance = fDeposit
iGoalMonths = 0

if fGoal > 0:
    while fGoalBalance < fGoal:
        fGoalInterest = fGoalBalance * fMonthlyRate
        fGoalBalance = fGoalBalance + fGoalInterest
        iGoalMonths = iGoalMonths + 1

    print(f"It will take: {iGoalMonths:,} months to reach goal of $ {fGoal:,.2f}")






































