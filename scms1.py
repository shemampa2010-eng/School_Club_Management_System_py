coding_club = {
   (101, "Alice"),
   (102, "Bob"),
   (103, "Charlie")
}

robotics_club = {
   (102, "Bob"),
   (104, "David"),
   (105, "Emma")
}

chess_club = {
   (101, "Alice"),
   (105, "Emma"),
   (106, "Frank")
}
while True :
    print("\n===== SCHOOL CLUB MANAGEMENT =====")
    print("1. View Club Members")
    print("2. Add Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Show All Unique Students")
    print("6. Show Students in Both Coding and Robotics")
    print("7. Show Coding Club Only Students")
    print("8. Show Students in Coding OR Robotics but Not Both")
    print("9. Check Student Membership")
    print("10. Club Statistics")
    print("0. Exit")

    choice = input ("Which operation do you want to do? ")

    if choice == "1":
        club = input("Coding / Robotics / Chess: ")

        if club == "Coding":
            for student_id, student_name in coding_club:
                print(student_id, "-", student_name)

        elif club == "Robotics":
            for student_id, student_name in robotics_club:
                print(student_id, "-", student_name)

        elif club == "Chess":
            for student_id, student_name in chess_club:
                print(student_id, "-", student_name)

        else:
            print("Invalid club")
    
    elif choice == "2":
        club = input("Coding / Robotics / Chess: ")
        if club == "Coding":
            student_id = input("Enter ID: ")
            student_name = input("Enter Name: ")

            student = (student_id, student_name)

            coding_club.add(student)

            print("Student added to Coding Club")
            print (coding_club)

        elif club == "Chess":
            student_id = input("Enter ID: ")
            student_name = input("Enter Name: ")

            student = (student_id, student_name)

            chess_club.add(student)

            print("Student added to Chess Club")
            print(chess_club)

        elif club == "Robotics":
            student_id = input("Enter ID: ")
            student_name = input("Enter Name: ")

            student = (student_id, student_name)

            robotics_club.add(student)

            print("Student added to Robotics Club")
            print(robotics_club)
    if choice == "5":
        for student in coding_club | chess_club | robotics_club :
            print (student)
    if choice == "0":
        break
    if choice == "6":
        for student in coding_club & robotics_club :
            print (student)
    if choice == "7":
        for student in coding_club - robotics_club :
            print (student)
    if choice == "8" :
        result = coding_club ^ robotics_club
        for student_id, student_name in result :
            print (student_id, "-" , student_name)
    if choice == "10":
        print ("Coding club: ", len(coding_club), " students")
        print ("Robotics club: ", len(robotics_club), " students")
        print ("Chess Club: ", len(chess_club), " students")
        print ("\nTotal Unique Students: ", len(coding_club | chess_club | robotics_club))
    if choice == "9":
        entered_id = int(input ("Your ID pls: "))
        for enteredid , name in coding_club | chess_club | robotics_club :
            if enteredid == entered_id :
                print ("---Acces Acceptee---")
            else :
                print ("---Acces Non-Acceptee---")
    elif choice == "3":
        club = input("Coding / Robotics / Chess: ")
        student_id = int(input("Enter ID: "))
        new_name = input("New Name: ")

        if club == "Coding":
            for e, name in coding_club:
                if e == student_id:
                    coding_club.remove((e, name))
                    coding_club.add((e, new_name))
                    print("Student updated")
                    break

        elif club == "Robotics":
            for f, name in robotics_club:
                if f == student_id:
                    robotics_club.remove((f, name))
                    robotics_club.add((f, new_name))
                    print("Student updated")
                    break

        elif club == "Chess":
            for f, name in chess_club:
                if f == student_id:
                    chess_club.remove((f, name))
                    chess_club.add((f, new_name))
                    print("Student updated")
                    break
    elif choice == "4":
        club = input ("Coding / Robotics / Chess: ")
        entered_id = int(input ("Student's ID: "))
        if club == "Coding":
            for s, name in coding_club :
                if s == entered_id :
                    coding_club.remove((entered_id , name))
                    break
            
