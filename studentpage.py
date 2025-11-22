from studentallfeatures import student_assignments,student_dashboard,student_notes,student_project,student_attendance,student_feedback
def studentpage():
    print("this your student panel")
    print("choose your option to processes----")
    print(" classes of the  student dashboard option-1 ")
    print("notes of the  student dashboard option-2")
    print("assignments of the student dashboard option-3")
    print("projects of the student dashboard option-4")
    print("")
    op=int(input("enter the uesr option"))
    if op==1:
        student_dashboard()
        student_notes()
    if op==2:
        student_dashboard()
        student_assignments()
    if op==3:
        student_dashboard()
        student_project()
    if op==4:
        student_dashboard()
        student_attendance()
    if op==5:
        student_dashboard()
        student_feedback()
    else:
        print("your enter the invalid option")
        
