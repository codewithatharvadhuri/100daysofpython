print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("how much percent tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tippercent=tip/100
totaltip=bill*tippercent
tbill=bill+totaltip
eachpersonbill=tbill/people
print("each person needs to pay $",eachpersonbill)



