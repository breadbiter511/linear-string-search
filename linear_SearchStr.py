letter = ["q","w","e","r","t","y","u","i","i","o","p"]
result = str(input("what letter would you like to find "))
for i in letter:
    if i == result:
        print("letter exsists in the list")
        found = True
        break
    else:
        found = False

if found == False:
    print("letter could not be found")