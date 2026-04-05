# Used to iterate block of code as long as test expression is true
# Test expression is checked first, if expression is evaluated to true then body of loop is executed
# Conditions are used to stop the loops
# Can iterate on list, strings, tuples, dictionary

# while test_expression:
#   body of while loop
city=("Melborne","sydnery","tournto")
i=0
while i<2:
    print(i)
    print("underside the lopp")
    print(city[i])
    i=i+1

    print("Inside the loop")
print("out of while loop")



