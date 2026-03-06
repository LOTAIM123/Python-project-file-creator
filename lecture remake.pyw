import datetime as time
from tkinter import *

#function >:D
def create():
    try:
        File_name = str(name.get())

        with open(File_name +"_"+ Creation_date +".py", "x") as f:
            Results.config(text = f"{File_name +"_"+ Creation_date +".py Created!"}")
                    
    except FileExistsError:
        Results.config(text = f"Project with this name already exists! Try again.")

#looks
root = Tk()
root.title("Project creator")

root.minsize(width=600, height=300)
root.maxsize(width=600, height=300)

name = StringVar()


#veriables
DATE = time.datetime.now()
Creation_date = DATE.strftime("%x").replace("/", "_")


#text and stuff :p
Title = Label(root, text="Create your new project!", font=("Arial", 16, "bold"))

just_text = Label(root, text="Name:", font=("Arial", 16, "bold"))

enter_name = Entry(root, text="Name", textvariable= name, font=("Arial", 16, "bold"))

Create_btn = Button(root,text = "Create", command=create, font=("Arial", 16, "bold"))

Results = Label(root, text= "", font=("Arial", 16, "bold"))


#pos
#centers igs
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=1)


#stuf pos
Title.grid(row=1, column=1)
just_text.grid(row=2, column=1)
enter_name.grid(row=3, column=1)
Create_btn.grid(row=4, column=1)
Results.grid(row=5, column=1)


root.mainloop()