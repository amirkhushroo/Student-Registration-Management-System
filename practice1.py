import tkinter as tk
from tkinter import ttk 
from tkinter import messagebox 
import csv 
import os 


root=tk.Tk()
root.configure(bg='blue')
root.title('APPLICATION FORM FOR STUDENT')
root.geometry('400x200')

label_act=tk.Label(root,text="INTEGRAL UNIVERSITY ",font=('Arial',20,'bold'),anchor="center")
label_act.grid(row=0,column=0,columnspan=3,sticky='w')

field={}



name_var=tk.StringVar()
tk.Label(root,text="Name",width=15,anchor="w").grid(row=1,column=1,sticky='w',padx=10,pady=5)
entry_name=tk.Entry(root,width=30,textvariable=name_var)
entry_name.grid(row=1,column=2,padx=10,pady=5)
entry_name.focus()

fname_var=tk.StringVar()
tk.Label(root,text="Father_name",width=15,anchor="w").grid(row=2,column=1,sticky='w',padx=10,pady=5)
entry_fname=tk.Entry(root,width=30,textvariable=fname_var)
entry_fname.grid(row=2,column=2,padx=10,pady=5)

mname_var=tk.StringVar()
tk.Label(root,text="Mother_name",width=15,anchor="w").grid(row=3,column=1,sticky="w",padx=10,pady=5)
entry_mname=tk.Entry(root,width=30,textvariable=mname_var)
entry_mname.grid(row=3,column=2,padx=10,pady=5)

email_var=tk.StringVar()
tk.Label(root,text="E-mail",width=15,anchor="w").grid(row=4,column=1,sticky="w",padx=10,pady=5)
entry_mail=tk.Entry(root,width=30,textvariable=email_var)
entry_mail.grid(row=4,column=2,padx=10,pady=5)


gender_var=tk.StringVar(value="Male")
tk.Label(root,text="Gender",width=15,anchor="w").grid(row=5,column=1,sticky="w",padx=10,pady=5)
tk.Radiobutton(root,text="Male",variable=gender_var,value="Male").grid(row=5,column=2)
tk.Radiobutton(root,text="Female",variable=gender_var,value="Female").grid(row=5,column=3)


mob_var=tk.StringVar()
tk.Label(root,text="Student_Mobile_NO",width=15,anchor="w").grid(row=6,column=1,sticky="w",padx=10,pady=5)
entry_mob=tk.Entry(root,width=30,textvariable=mob_var)
entry_mob.grid(row=6,column=2,padx=10,pady=5)


pa_var=tk.StringVar()
tk.Label(root,text="Parent_Mobile_NO",width=15,anchor="w").grid(row=7,column=1,sticky="w",padx=10,pady=5)
entry_pname=tk.Entry(root,width=30,textvariable=pa_var)
entry_pname.grid(row=7,column=2,padx=10,pady=5)

addt_var=tk.StringVar()
tk.Label(root,text="Temp_Address",width=15,anchor="w").grid(row=8,column=1,sticky="w",padx=10,pady=5)
entry_add=tk.Entry(root,width=30,textvariable=addt_var)
entry_add.grid(row=8,column=2,padx=10,pady=5)

addp_var=tk.StringVar()
tk.Label(root,text="Perma_Address",width=15,anchor="w").grid(row=9,column=1,sticky="w",padx=10,pady=5)
entry_addp=tk.Entry(root,width=30,textvariable=addp_var)
entry_addp.grid(row=9,column=2,padx=10,pady=5)

prof_var=tk.StringVar()
tk.Label(root,text="Profession",width=15,anchor="w").grid(row=10,column=1,padx=10,pady=5,sticky="w")
prof_combo=ttk.Combobox(root,width=27,textvariable=prof_var,state='readonly')
prof_combo['values']=('Professor','Student','Other')
prof_combo.current(0)
# entry_prof=tk.Entry(root,width=30,textvariable=prof_var)
prof_combo.grid(row=10,column=2,padx=10,pady=5)


cour_var=tk.StringVar()
tk.Label(root,text="Course",width=15,anchor="w").grid(row=11,column=1,sticky="w",padx=10,pady=5)
cour_combo=ttk.Combobox(root,width=27,textvariable=cour_var,state='readonly')
cour_combo['values']=('B.Tech','BCA','BBA','ohter')
cour_combo.current(0)
cour_combo.grid(row=11,column=2,padx=10,pady=5)


def submit_form():
    data = {label: entry.get() for label,entry in field.items()}
    file_exists = os.path.isfile("student_data.csv")

    with open("student_data.csv", "a", newline="") as file:
     writer = csv.writer(file)

     if not file_exists:
        writer.writerow([
            "Name",
            "Father Name",
            "Mother Name",
            "Email",
            "Gender",
            "Student Mobile",
            "Parent Mobile",
            "Temporary Address",
            "Permanent Address",
            "Profession",
            "Course"
        ])
        
     writer.writerow([
        name_var.get(),
        fname_var.get(),
        mname_var.get(),
        email_var.get(),
        gender_var.get(),
        mob_var.get(),
        pa_var.get(),
        addt_var.get(),
        addp_var.get(),
        prof_var.get(),
        cour_var.get()
    ])

    data={

        'Name':name_var.get(),
        'Father':fname_var.get(),
        'Mother':mname_var.get(),
        'Email':email_var.get(),
        'Gender':gender_var.get(),
        'Student':mob_var.get(),
        'Parent':pa_var.get(),
        'Temp':addt_var.get(),
        'Perma':addp_var.get(),
        'Profess':prof_var.get(),
        'Course':cour_var.get()
    }
    

    for k,v in data .items():
        print(f"{k} : {v}")

    entry_name.delete(0,tk.END)
    entry_fname.delete(0,tk.END)
    entry_mname.delete(0,tk.END)
    entry_mail.delete(0,tk.END)
    entry_mob.delete(0,tk.END)
    entry_pname.delete(0,tk.END)
    entry_add.delete(0,tk.END)
    entry_addp.delete(0,tk.END)
    prof_combo.delete(0,tk.END)
    cour_combo.delete(0,tk.END)


def clear_form():
    entry_name.delete(0,tk.END)
    entry_fname.delete(0,tk.END)
    entry_mname.delete(0,tk.END)
    entry_mail.delete(0,tk.END)
    entry_mob.delete(0,tk.END)
    entry_pname.delete(0,tk.END)
    entry_add.delete(0,tk.END)
    entry_addp.delete(0,tk.END)
    prof_combo.delete(0,tk.END)
    cour_combo.delete(0,tk.END)


def popup():
   messagebox.showinfo("Your data is succesfully inserted........")


def submt():
   submit_form()
   popup()


tk.Button(root,text="Submit",command=submt,bg="red").grid(row=13,column=3,padx=10,pady=5)
tk.Button(root,text="clear",command=clear_form,bg="green").grid(row=13,column=1,padx=10,pady=5)
root.mainloop()

