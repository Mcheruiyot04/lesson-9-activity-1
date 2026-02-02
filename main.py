medical_issue=str(input("do you have any medical issue yes or no"))
attendance=int(input("enter your attendance percentage"))

if medical_issue=="yes":
    print("you are allowed to sit in the exam")
else:
    if attendance>=75:
        print("you are allowed to sit in the exam")
    else:
        print("you are not allowed to sit in the exam")