from tkinter import *

root = Tk()
root.title("Color Changer")
root.geometry("600x300")


def additem():
    color = entry.get()
    if color:
        listbox.insert(END, color)
        entry.delete(0, END)

def delitem():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)

def change_bg(event):
    selected = listbox.curselection()
    if selected:
        color = listbox.get(selected)
        try:
            root.configure(bg=color)
        except:
            pass 


Label(root, text="Enter a color name:", font=("Arial", 12)).pack(pady=5)

entry = Entry(root, width=25)
entry.pack(pady=5)

add_btn = Button(root, text="ADD COLOR", width=15, command=additem)
add_btn.pack(pady=5)

delete_btn = Button(root, text="DELETE COLOR", width=15, command=delitem)
delete_btn.pack(pady=5)


frame = Frame(root)
frame.pack(pady=10)

scrollbar = Scrollbar(frame, orient=VERTICAL)
scrollbar.pack(side=RIGHT, fill=Y)

listbox = Listbox(frame, width=30, height=8, yscrollcommand=scrollbar.set)
listbox.pack(side=LEFT)

scrollbar.config(command=listbox.yview)


colors = ["red", "blue", "green", "yellow", "pink", "black", "white", "purple"]
for c in colors:
    listbox.insert(END, c)

listbox.bind("<<ListboxSelect>>", change_bg)

root.mainloop()
