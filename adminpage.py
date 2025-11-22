
from adminallfeatures import student_add,student_delete,student_get,student_update,recording_class
def admin():
    print("this your admin panel")
    print("choose your option to processes----")
    print("add a student data in the db choose option-1")
    print("get the student data in the db choose option-2 ")
    print("update the student data in the db choose opton-3")
    print("delete the student data in the db choose option-4")
    print("uploaded the recording in the database choose option-5")
    op=int(input("enter the your choice"))
    if op==1:
        student_add()
    if op==2:
        student_get()
    if op==3:
        student_update()
    if op==4:
        student_delete()
    if op==5:
        recording_class()
    if op==6:
    