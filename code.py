##استخدام مكتبة تكنتر من اجل الواجهة
#استخدام مكتبة جيسونمن اجل تذكروحفظ البيانات  من اجل عدم فقدها  
from tkinter import *
from tkinter import scrolledtext
import json
try:
    with open('hidar.json','r',encoding='utf-8')  as f :
        pro = json.load(f)
except:
    pro={}
def add():
    name=entry1.get()
    price=entry2.get()
    pro[name]=price
    
    with open('hidar.json','w',encoding='utf-8') as f :
        json.dump(pro,f,ensure_ascii=False)
    labelr.config(text=' sucses ',fg='blue')
    
def sear():
    labelr.config(text='')
    name = entrys.get()
    if name in pro :
        labelr2.config(text=f'price : {pro[name]} l.s')
    else :
        labelr2.config(text=' not find ')
def rest():
       labelr.config(text='')
       labelr2.config(text='')
       label9.config(text='')
       entry1.delete(0,END)
       entry2.delete(0,END)
       entrys.delete(0,END)
       
            
def show() :
               	size=list.size()
               	A=entry1.get()
               	B=entry2.get()
               	list.insert(END,A+':'+B)
                   
def delt():
               list.delete(END)               	
               
        
wind = Tk()
wind.geometry('200x450')
wind.title('shop')
wind.config(bg='black')
scrol =scrolledtext.ScrolledText( font=("Arial", 12), bg="black",bd=10 ,fg='white')
labelt=Label(text=('"shop app"'),bg='black',font=('Arial',10),fg='white',bd=5)
list=Listbox(bg='silver',fg='black')
label9=Label(text=(''),bg='black',font=('Arial',10),fg='white',bd=5)

label10=Label(text=(''),bg='black',font=('Arial',10),fg='white',bd=5)

label11=Label(text=(''),bg='black',font=('Arial',10),fg='white',bd=5)

labelline=Label(text=('-'*1000),bg='black',font=('Arial',10),fg='white',bd=5)

labelr=Label(text='',bg='black',fg='white',bd=5,font=('Arial',13))

label1=Label(text=' name of goods :',bg='black',font=('Arial',10),fg='gold',bd=5)

entry1=Entry()

label2=Label(text=' price of goods :',bg='black',font=('Arial',10),fg='gold',bd=5)

entry2=Entry()

btn= Button(text='save',command=add)

entrys=Entry()

btn2= Button(text='search',command=sear)

labels=Label(text='Enter a name of goods :',fg='gold',bg='black')

labelr2=Label(text='',fg='blue',bg='black',font=('Arial',13))
labell=Label(text=('-'*1000),bg='black',font=('Arial',7),fg='white',bd=5)

btnr=Button(text='rest',command=rest,fg='red')
btn9=Button(text='show',command=show,fg='red')
btnl=Button(text='delte',command=delt,fg='black')
##########
label1.place(x=1,y=60)
entry1.place(x=100,y=120)
label2.place(x=1,y=170)
entry2.place(x=100,y=230)
btn.place(x=470,y=105)
labelr.place(x=100,y=180)
labelline.place(x=0,y=250)
labels.place(x=1,y=290)
entrys.place(x=100,y=350)
btn2.place(x=470,y=320)
labelr2.place(x=100,y=400)
btnr.place(x=570,y=600)
btn9.place(x=1,y=600)
label9.place(x=1,y=700)
list.place(x=0,y=800)
btnl.place(x=400,y=850)
labell.place(x=0,y=650)
labelt.place(x=270,y=0)
wind.mainloop()








    

        