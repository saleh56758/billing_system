print("WELCOME!")
height=int(input("What is your height?\n"))
bill=0
if height>=120:
    print("ENJOY!")
    age=int(input("Enter age.\n"))
    if age<=15:
        bill=12    
        print("For child 12$.")
    elif age==16:
        bill=5
        print("For teenager 5$.")
    else:
        bill=20
        print("For adult 20$.")
    want_photo=input("Do you want photo? Yes or No?\n")
    if want_photo=="yes":
       bill+=3
    print(f"Your bill is {bill}$")
else:
    print("sorry!") 