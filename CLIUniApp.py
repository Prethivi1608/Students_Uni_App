import random

import csv

import pandas as pd

import fileinput

file_path = "students.data"

class Course:
    def __init__(self,course_name):
        self.course_name = course_name

    def createcourseID(self):
        self.courseID = random.randint(1,999)
        self.courseID = str(self.courseID).zfill(3)
        return self.courseID
    
    def coursemarks(self):
        self.marks = random.randint(25,100)
        self.marks = str(self.marks).zfill(3)
        self.marks = int(self.marks)
        return self.marks
    
    def grade_calculator(self):
        if int(self.marks)<50:
            self.grade = "Z"
            return self.grade
        elif int(self.marks)<65 & int(self.marks)>=50:
            self.grade = "P"
            return self.grade
        elif int(self.marks)<75 & int(self.marks)>=65:
            self.grade = "C"
            return self.grade
        elif int(self.marks)<85 & int(self.marks)>=75:
            self.grade = "D"
            return self.grade
        else:
            int(self.marks)>=85
            self.grade = "HD"
            return self.grade

    def pass_fail(self):
        if int(self.marks)>50:
            self.result = "P"
            return self.result
        else:
            self.result = "F"
            return self.result


class Student(Course):
    def __init__(self,firstname=str(),lastname=str(),password=str()):
        self.firstname = firstname
        self.lastname = lastname
        self.password = password

    def createStudentID(self):
        self.StudentID = random.randint(1,999999)
        self.StudentID = str(self.StudentID).zfill(6)
        return self.StudentID
    
    def create_emailID(self):
        stu_email = self.firstname+"."+self.lastname+"@university.com"
        return stu_email
    
    def get_values(self):
        self.firstname = input("Enter the first name:")
        self.lastname = input("Enter the last name:")
        self.password = input("Enter the password:")

    
    def change_password(self):
        oldpassword = input("Enter your old password:")
        newpassword = input("Enter your new password:")

        if oldpassword == self.password:
            self.password = newpassword
            students_list.append(self.password)
            with open(file_path,"r") as file:
                content = file.read()
            content = content.replace(str(oldpassword),str(newpassword))
            with open(file_path,"w") as file:
                file.write(content)

            print("Password Changed successfully !!")
            self.home_screen()
        else:     
            print("Please check your password !! Wrong password !!")
            self.home_screen()

    def choose_course(self):
        self.course_selected = []
        self.course_details = {}
        for i in available_courses:
            print(i.course_name)
        for i in available_courses:
            print(i.course_name)
            a = input("\nEnrol?(Y/N)")
            if a == "Y":
                self.course_selected.append(i)
                count = len(self.course_selected)
                if count==4:
                    break
        print("You have exceeded the courses for this semester")
        print("Your enrolled courses are:") 
        for i in self.course_selected:
            print(i.course_name)
        for i in self.course_selected:
            self.course_details[i.course_name] = (i.createcourseID(),i.coursemarks(),i.grade_calculator(),i.pass_fail())
        self.df_course = pd.DataFrame.from_dict(self.course_details,orient='index',columns=["ID","Marks","Grade","Result"])
        self.home_screen()

    def view_enrolled_list(self):
        print(self.df_course)
        self.home_screen()    

    def remove_subject(self):
        for i in self.course_selected:
                print(i.course_name)
        for i in self.course_selected:
            print(i.course_name)
            a = input("\nRemove?(Y/N)")
            if a == "Y":
                self.course_selected.remove(i)
        
        print("Your enrolled courses are:") 
        for i in self.course_selected:
            print(i.course_name)

            self.home_screen()
    
    def home_screen(self):
        print("\nWelcome to UniAPP\n")
        
        print("\n1. Enrol a subject \n2. Remove a subject \n3. Show current Enrolment list \n4. Change password \n5. Main Window \n6. Exit")
        option = input("\n Please choose(number) the operation you have to perform:")
        if option == "1":
            self.choose_course()
        elif option == "2":
            self.remove_subject()
        elif option == "3":
            self.view_enrolled_list()
        elif option == "4":
            self.change_password()
        elif option == "5":
            main()
        elif option == "6":
            exit()
        else:
            print("Please check the input the value you have entered !!")

    
    def login(self):
        login_username = input("Enter the username:")
        login_password = input("Enter the password:")
        self.verify_credentials(login_username,login_password)

    def verify_credentials(self,username,password):
        if str(username) == str(self.create_emailID()):
            if str(password) == str(self.password):
                print("taking you to the homscreen..")
                self.home_screen()   
        else:
            print("Wrong credentials !! Please try again !!")
            self.login()

#Admin Functions
    def admin_controller(self):
        admin_controller = input("Enter the Option:\n1.View Students \n2.View by Grade \n3.View by Result \n4.Remove/Clear Students Data \n5.Back to Main Page \n6.Exit")
        if admin_controller == "1":
            view_students()
            self.admin_controller()
        elif admin_controller == "2":
            self.organise_by_grades()
        elif admin_controller == "3":
            self.organise_passfail()
        elif admin_controller == "4":
            # remove_clear_student()
            pass
        elif admin_controller == "5":
            main()
        elif admin_controller == "6":
            exit()


    def organise_by_grades(self):
        org_grad_controller = input("1. Descending\n2. Ascending")
        if org_grad_controller == "1":
            df = self.df_course.sort_values("Marks",ascending=False)
            print(df)
            self.admin_controller()
        else:
            df = self.df_course.sort_values("Marks")
            print(df)
            self.admin_controller()


    def organise_passfail(self):
        pass_fail_controller = input("1. Pass\n 2.Fail")
        if pass_fail_controller == "1":
            print([self.df_course["result"]=='P'])
            self.admin_controller()
        else:
            print([self.df_course["result"]=='F'])
            self.admin_controller()


        
def view_students():
    student_details = {}
    for i in students_list:
        student_details[i.firstname] = (i.createStudentID(),i.firstname,i.lastname,i.create_emailID())
    df_student = pd.DataFrame.from_dict(student_details,orient='index',columns=["StudentID","FirstName","LastName","EmailID"])
    print (df_student)
                        



def append_list(list,obj):
    list.append(obj)   


def viewStudents():
    with open(file_path,"r") as file:
        data = file.read()
        print(data)

available_courses = []


Course1 = Course("Control Systems")
append_list(available_courses,Course1)
Course2 = Course("Data science")
append_list(available_courses,Course2)
Course3 = Course("Business Inteliigence")
append_list(available_courses,Course3)
Course4 = Course("Software Devolopment")
append_list(available_courses,Course4)
Course5 = Course("Aritifical Intelligence")
append_list(available_courses,Course5)
Course6 = Course("Business Analytics")
append_list(available_courses,Course6)
Course7 = Course("Statistics")
append_list(available_courses,Course7)
Course8 = Course("Engineering drawing")
append_list(available_courses,Course8)


students_list = []
new_student = Student()



def main():

    students_dict = {}
    print("Welcome to the UniApp\n")
    stu_adm = input("Student = 1\n Admin = 2\n")
    if stu_adm == "1":
        print("\n Enter the following details to register with us..")
        new_student.get_values()
        append_list(students_list,new_student)
        for i in students_list:
            students_dict[i.firstname] = (i.createStudentID(),i.firstname,i.lastname,i.create_emailID())
        students_df = pd.DataFrame.from_dict(students_dict,orient='index',columns=["StudentID","FirstName","LastName","EmailID"])
        with open(file_path,"a") as file:
            content = file.write(str(students_df))
        
        print("\nYour Student ID is:", new_student.createStudentID())
        print("\nYour Email ID is:", new_student.create_emailID())

        print("Thank you for registering with us..\n")
        print("Please enter your credentials to login\n")
        print("Note: username is your email id\n")

        new_student.login()

    
    else:
        print("Hello Admin! Welcome to the UniAPP")
        for i in students_list:
            print(i.firstname)
        for i in students_list:
            print(i.firstname)
            admin_con = input("Confirm (Y/N)?")
            if admin_con == "Y":
                i.admin_controller()
        


        
        
        


# main()

data_1 = pd.read_fwf("students.data")
print(type(data_1))

# with open(file_path,"r") as file:
#         data = file.read()
#         print(data)
        
        

        
    