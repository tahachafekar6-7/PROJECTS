students = []

def add_student():
    student_id = int(input("Input Student Id"))
    student_name =input("Input Name")
    age = int(input ("age "))
    course = input ("COURSE?")
    marks = float(input("marks ?"))

    student ={
        "id":student_id,
        "name":student_name,
        "age":age,
        "course":course,
        "marks":marks
    }
    students.append(student)
    print ("Student was added Successfully")

def view_student():
    for student in students:
        print (student["id"])
        print (student["name"])
        print (student["age"])
        print(student["course"])
        print (student["marks"])

def search_student():
    student_id=int(input ("Enter student id "))
    for student in students:
            if student["id"]==student_id:
                 print (student)
                 return 

    print ("Student not Found")

def update_student():
     student_id = int(input ("Enter student ID"))

     for student in students:
          if student_id ==student["id"]:

               student["name"]= (input("Enter new name"))
               student["course"]=(input("Enter new course"))
               student["age"]=(input("Enter new age"))
               student["marks"]= (float(input("enter new marks ")))
               return 
     print("Student id not found ")

def delete_student():
     student_id =int(input("Enter student id "))
     for student in students:
          if student_id==student["id"]:
               students.remove(student)
               print ("student removed succesfully")
               return 
     print("stduent not found ")

while True:
     print("/nStudent Management System")
     print("1.ADD STUDENT")    
     print("2.VIEW STUDENT ")  
     print("3.SEARCH STUDENT")  
     print("4.UPDATE STUDENT")  
     print("5.DELETE STUDENT")  
     print("6.BREAK STUDENT")

     choice =int(input("Enter the choice "))

     if choice ==1:
         add_student()
     elif choice ==2:
          view_student()
     elif choice ==3:
          search_student()
     elif choice==4:
          update_student()
     elif choice==5:
          delete_student()
     elif choice==6:
          print("Thank you!")
          break
     else:
          print ("Invalid input")
                                 


