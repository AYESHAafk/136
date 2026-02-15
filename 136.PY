from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename
window = Tk()
window.title("text editor")
window.geometry("600x300")
window.configure(bg="#FFFFFF")
window.rowconfigure(0,minsize=800,weight=1)
window.columnconfigure(1,minsize=800,weight=1)

def openfile():
    """open file"""
    filepath = askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not filepath:
        return
    txt_edit.delete(1.0,END)
    with open(filepath,"r") as input_file:
        text=input_file.read()
        txt_edit.insert(END,text)
        input_file.close()
    window.title(f"text editor-{filepath}")    
    
def savefile():
    filepath=asksaveasfilename(defaultextension="text",filetypes=[("Text Files","*.txt"),("All Files","*.*")])
    if not filepath:
        return
    with open(filepath,"w") as output_file:
        text=txt_edit.get(1.0,END)
        output_file.write(text)
    window.title(f"text editor-{filepath}") 
    
txt_edit=Text(window)
fr_buttons=Frame(window,relief=RAISED,bd=5)
btn_open=Button(fr_buttons,text="open",command=openfile)
btn_save=Button(fr_buttons,text="Save as",command=savefile)
btn_open.grid(row=0,column=0,sticky="ew",pady=5,padx=5)
btn_save.grid(row=1,column=0,sticky="ew",padx=5)
fr_buttons.grid(row=0,column=0,sticky="ns")
txt_edit.grid(row=0,column=1,sticky="nsew")

window.mainloop()