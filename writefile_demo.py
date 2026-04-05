f=open("C:\\Users\\nares\\OneDrive\\Desktop\\Data Bricks Documents\\writedemo1.txt" , "w")


l=[12,13,24,24,45,46,57,57,5]

for item in l:
    f.write(str(item)+"\n")

f.close()