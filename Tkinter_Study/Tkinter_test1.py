import tkinter as tk
root = tk.Tk()                  #Create windows
root.title("Windows")           # Name

label = tk.Label(root,                      #คุณสมบัติ (Options) ของ Label:
                 text="hello Jadsada",
                 #image=Photo,
                 font=("Helvetica",16),
                 bg= "lightblue",
                 fg= "blue",                #fg (foreground): ใช้เพื่อกำหนดสีข้อความ
                 width=20,
                 height= 2,                 #height: กำหนดความสูงของ Label (ในจำนวนบรรทัด)
                 anchor="center",           #anchor: ใช้เพื่อกำหนดตำแหน่งของข้อความหรือภาพ (ตัวแรกสุด เช่น n, s, e, w, center)
                 justify="right"            #justify: ใช้เพื่อกำหนดลักษณะการจัดข้อความหลายบรรทัด (left, center, right)
                 )
#Position adjust and method
label.pack(pady=10)                         # ทำให้ Label อยู่กลางแนวตั้งและแนวนอน pady=??
#label.grid(row=50,column=5)
label.place(x=50,y=50)                      #place(): ใช้เพื่อกำหนดตำแหน่งของ Label อย่างเฉพาะเจาะจง
label.config(text="123456789")              #config() หรือ configure(): ใช้เพื่อเปลี่ยนแปลงคุณสมบัติของ Label ที่มีอยู่   >> Change text

root.mainloop()