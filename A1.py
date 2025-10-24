score = int(input("Have you missed any tests? press 1 for yes 2 for no : "))
note = int(input("Do you have a doctors note? 1 for yes 2 for no : "))
if score == 1 :
    print(note)
    if note == 1 :
        print("You can go!")
    else :
        print("You cant go..")
else :
    print("You can go!")    