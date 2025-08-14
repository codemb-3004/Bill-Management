from tkinter import *

root=Tk()
root.geometry("1000x500")
root.title("Bill Management System")
root.resizable(False, False)

def Total():
    try:a1=int(dosa.get())
    except: a1=0
    try:a2=int(cookies.get())
    except: a2=0
    try:a3=int(tea.get())
    except: a3=0
    try:a4=int(coffee.get())
    except: a4=0
    try:a5=int(juice.get())
    except: a5=0
    try:a6=int(pancakes.get())
    except: a6=0
    try:a7=int(eggs.get())
    except: a7=0

    #define cost of each item per quentity
    c1=a1*60
    c2=a2*30
    c3=a3*10
    c4=a4*10 
    c5=a5*20
    c6=a6*35
    c7=a7*7

    lbl_total=Label(f2,font=("arial",20,"bold"),text="Total",bg="black",fg="lightblue",width=16)
    lbl_total.place(x=0,y=50)
    
    entry_total=Entry(f2,font=("aria",20,'bold'),textvariable=Total_Bill,bd=6,width=15,bg="lightblue",fg="black")
    entry_total.place(x=20,y=100)

    totalcost=c1+c2+c3+c4+c5+c6+c7
    string_bill="Rs. "+str('%.2f' % totalcost)
    Total_Bill.set(string_bill)

def Reset():
    entry_dosa.delete(0, END)
    entry_cookies.delete(0, END)
    entry_tea.delete(0, END)
    entry_coffee.delete(0, END)
    entry_juice.delete(0, END)
    entry_pancakes.delete(0, END)
    entry_eggs.delete(0, END)

Label(text="Bill Management System", font=("Arial", 33, "bold"), bg="lightblue", fg="black",width="300",height="2").pack(fill=X)

#MENU CARD
f=Frame(root,bg="lightblue",highlightthickness=2,relief=GROOVE,highlightbackground="black",width=300,height=370)
f.place(x=10,y=118)

Label(f,text="Menu",font=("Arial", 40, "bold"),bg="lightblue",fg="black").place(x=80,y=0)

Label(f,font=("Lucida Calligraphy",15,"bold"),text="Dosa..........Rs.60/plate",fg="black",bg="lightblue").place(x=10,y=80)
Label(f,font=("Lucida Calligraphy",15,"bold"),text="Cookies......Rs.30/plate",fg="black",bg="lightblue").place(x=10,y=110)
Label(f,font=("Lucida Calligraphy",15,"bold"),text="Tea............Rs.10/cup",fg="black",bg="lightblue").place(x=10,y=140)
Label(f,font=("Lucida Calligraphy",15,"bold"),text="Coffee........Rs.10/cup",fg="black",bg="lightblue").place(x=10,y=170)
Label(f,font=("Lucida Calligraphy",15,"bold"),text="Juice.........Rs.20/glass",fg="black",bg="lightblue").place(x=10,y=200)
Label(f,font=("Lucida Calligraphy",15,"bold"),text="Pancakes..Rs.35/plate",fg="black",bg="lightblue").place(x=10,y=230)
Label(f,font=("Lucida Calligraphy",15,"bold"),text="Eggs..........Rs.07/egg",fg="black",bg="lightblue").place(x=10,y=260)

#BILL
f2=Frame(root,bg="lightblue",highlightthickness=1,highlightbackground="black",width=300,height=370)
f2.place(x=690,y=118)

Bill=Label(f2,text="Bill",font=("aria", 25, 'bold'),bg="lightblue",fg="black")
Bill.place(x=120,y=10)

#Entry Work
f1=Frame(root,bd=5,height=370,width=300,relief=RAISED)
f1.pack()

dosa=StringVar()
cookies=StringVar()
tea=StringVar()
coffee=StringVar()
juice=StringVar()
pancakes=StringVar()
eggs=StringVar()
Total_Bill=StringVar()

#Label
lbl_dosa=Label(f1,font=("aria",20,"bold"),text="Dosa",width=12,fg="blue4")
lbl_dosa.grid(row=1,column=0)
lbl_cookies=Label(f1,font=("aria",20,"bold"),text="Cookies",width=12,fg="blue4")
lbl_cookies.grid(row=2,column=0)
lbl_tea=Label(f1,font=("aria",20,"bold"),text="Tea",width=12,fg="blue4")
lbl_tea.grid(row=3,column=0)
lbl_coffee=Label(f1,font=("aria",20,"bold"),text="Coffee",width=12,fg="blue4")
lbl_coffee.grid(row=4,column=0)
lbl_juice=Label(f1,font=("aria",20,"bold"),text="Juice",width=12,fg="blue4")
lbl_juice.grid(row=5,column=0)
lbl_pancakes=Label(f1,font=("aria",20,"bold"),text="Pancakes",width=12,fg="blue4")
lbl_pancakes.grid(row=6,column=0)
lbl_eggs=Label(f1,font=("aria",20,"bold"),text="Eggs",width=12,fg="blue4")
lbl_eggs.grid(row=7,column=0)


#Entry
entry_dosa=Entry(f1,font=("aria",20,"bold"),textvariable=dosa,bd=6,width=8,bg="lightblue",fg="black")
entry_dosa.grid(row=1,column=1)
entry_cookies=Entry(f1,font=("aria",20,"bold"),textvariable=cookies,bd=6,width=8,bg="lightblue",fg="black")
entry_cookies.grid(row=2,column=1)
entry_tea=Entry(f1,font=("aria",20,"bold"),textvariable=tea,bd=6,width=8,bg="lightblue",fg="black")
entry_tea.grid(row=3,column=1)
entry_coffee=Entry(f1,font=("aria",20,"bold"),textvariable=coffee,bd=6,width=8,bg="lightblue",fg="black")
entry_coffee.grid(row=4,column=1)
entry_juice=Entry(f1,font=("aria",20,"bold"),textvariable=juice,bd=6,width=8,bg="lightblue",fg="black")
entry_juice.grid(row=5,column=1)
entry_pancakes=Entry(f1,font=("aria",20,"bold"),textvariable=pancakes,bd=6,width=8,bg="lightblue",fg="black")
entry_pancakes.grid(row=6,column=1)
entry_eggs=Entry(f1,font=("aria",20,"bold"),textvariable=eggs,bd=6,width=8,bg="lightblue",fg="black")
entry_eggs.grid(row=7,column=1)

#Buttons
btn_reset=Button(f1,bd=5,fg="black",bg="lightblue",font=("arial",16,"bold"),text="Reset",width=10,command=Reset)
btn_reset.grid(row=8,column=0) 

btn_total=Button(f1,bd=5,fg="black",bg="lightblue",font=("arial",16,"bold"),text="Total",width=10,command=Total)
btn_total.grid(row=8,column=1)

root.mainloop()