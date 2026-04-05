# break: Breaks out from the nearest enclosing loop
# continue: Go to the start of nearest enclosing loop
#
# while <expression>:
#     <statement(s)>
#     break
#     <statement(s)>
#     continue
#     <statement(s)>
# <statement(s)>
#
# else clause:
# while <expression>:
#     <statement(s)>
# else:
#     <statement(s)>



city=("Melborne","sydnery","tournto")
i=0
while i<2:
    print(i)
    print("underside the lopp")
    print(city[i])
    i=i+1

    print("Inside the loop")
print("out of while loop")
