#### Xavier Nazario
#### Student ID 2512208
## Pseudocode
##   MAIN Function
# Step 1 Import random as r.
# Step 2 Generate 50 random integers from, -40
#   to 40, inclusive. THESE ARW CELSIUS TEMPS.
# Step 3 Display the lowest and highest temps
#   generated from list.
# Step 5 Determine where 0C is at and display
#   the index, even if not in list.
# Step 6 Create a sublist of 10 UNIQUE temps from
#   Celsius temp.
# Step 7 Sort the list
# Step 8 Pass the sublist to custom VALUE-RETURNING
#   FUNCTION (call thr funct).
# Step 9 In a for loop, use range function to
#   display a table with Celsius and Fahrenheit
#   temps.
# Step 10 Display averages of both temp scales.
##   VALUE-RETURN Function
# Step 1 Set celsius to fahrenheit formula
# Step 2 Use a list comprehension to create a
#   list of 10 Fahrenheit temperatures equivalent
#   to the list of Celsius temps.
# Step 3 Return the Fahrenheit list to main function.

##  Code for program7.py

# Import random

import random as r

def main():

# Use list comprehension to gen 50 integers, -40 to 40 inclusive
    clist1 = []
    for i in range(50):
        num = r.randint(-40,40)
        clist1.append(num)
    clist2 = [item for item in clist1]
    print(f'Lowest temp is',min(clist2),'C','and highest is',max(clist2),'C')
    if 0 in clist2:
        print(f'Found 0C at index', clist2[0])
    else:
        print('The temperature 0C was not found')
# Create sublist of 10 random integers from C temps in prior list,
#   and sort
    sublistc = r.choices(clist2,k=10)
    sublistc.sort()
    print('Sorted sample of ten equivalent temperatures')
# Pass to value-returning function
    flist = fah_equi(sublistc)
# Create/Display table of both temps using for loop and range funct
    print('CELSIUS\tFAHRENHEIT')
    for item in sublistc:
        print(item)
    print()
        
# Display averages for both
    ctot = 0
    for value in sublistc:
        ctot += value
    cavg = ctot / len(sublistc)
    ftot = 0.0
    for value in flist:
        ftot += value
    favg = ftot / len(flist)
    print(cavg, f'\t {favg:.1f}', '\t <--- averages')

def fah_equi(sublistc):
    cels = [c for c in sublistc]
    ftemps = [1.8 * c + 32 for c in cels]
    return ftemps
    
if __name__ == '__main__':
    main()
### Colloboration statement: I worked by myself.
