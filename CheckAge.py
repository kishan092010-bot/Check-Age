# Assigns variables and asks input from the user about their age
class1 = "10th grade"
student = int("Enter your age to verify that you're a 10th grade student:")

# Checks whether it's a 10th grade classroom and whether their age is appropriate for entering inside
if class1 == "10th grade":
    if student < 10:
        print("You cannot enter the classroom, since you're too young. Atleast, turn 10 to enter the classroom.")
    elif student > 20:
            print("You aren't a student anymore, you're an adult. So, you can't enter the classroom.")
    else:
         print("Welcome in!")
else:
     print("Sorry, this is isn't 10th grade classroom. Please find your way back to your classroom.")
            

