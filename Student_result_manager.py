student = {}

while True:
    print (f"1. Add Student")
    print (f"2. View Status")
    print (f"3. Check Result")
    print (f"4. Exit...")

    choice = input("Enter Your Choice")

 
   #Add Student 

    if choice == "1":
        name = input ("Enter Student Name: ")
        marks = int(input("Enter Student Mark: "))
        student[name] = marks
        print(f"{name} ~ Successfully Added")

    # View students
    elif choice == "2":
        if not student:
            print("No student records found.")
        else:
            print("\n--- Student Marks List ---")
            for name, marks in student.items():
                print(f"{name}: {marks}")

    # 3. Check individual result
    elif choice == "3":
        name = input("Enter student name to check result: ")
        if name in student:
            marks = student[name]

            print(f"{name}'s Marks: {student[name]}")

            if marks >= 40:
                print ("Pass")
            else:
                print ("Fail")
            
        else:
            print(f"No record found for '{name}'.")

    # 4. Exit program
    elif choice == "4":
        print("Exiting program. Goodbye!")
        break
        
    else:
        print("Invalid choice! Please select 1, 2, 3, or 4.")
    