# Program1.py
# this program is used to demonstrate the use of Entry Widgets.
# Use the OK button to print to the idle screen the contents of the Entry widget.
# hint:  you will find the use of an entry widget in kilo_converter2.py

from tkinter import *

class GUI_window:

    def __init__(self, master):
        self.master = master

        # The programme needs to be amended her to include an entry widget and a variable that will get the value from the
        # the entry widget.  This value can be stored in a class variable and used elsewhere in the programme
        # don't forget to pack the widget into the GUI!!!

        # create a variable to hold the value of the entry widget
        self.entryValue = StringVar()
        
        # create the 2 frames here, a top one for the label and entry
        # and a bottom one for the two buttons
        self.top_frame = Frame(self.master)
        self.bottom_frame = Frame(self.master)

        # ADD THE PYTHON CODE TO CREATE A LABEL AND AN ENTRY WIDGET HERE
                     
                                        
        
        

        self.buttonOK = Button(self.bottom_frame, text = "OK", command=self.processOK)
        self.buttonQuit = Button(self.bottom_frame, text = "Quit", bg = "red", fg = "yellow", command= self.master.destroy)
        self.buttonOK.pack( padx = 15, pady = 15, side= RIGHT)
        self.buttonQuit.pack( padx = 15, pady = 15, side= RIGHT)

        # pack everything here
        self.top_frame.pack()
        self.bottom_frame.pack()
        

    def processOK(self):
        # This function needs to be changed to print somthing relevant here
        # you need to have a variable that will get the contents of the entry box

        # WRITE THE PYTHON CODE TO GET THE DATA FROM THE ENTRY WIDGET HERE
        
        # WRITE THE PYTHON CODE TO PRINT THE VALUE TO THE IDLE INTERFACE HERE. USE THE "f" STYLE
        # OF STRING PRINTING
        print("This is where the print statement should go")
        
        
def main():
    root = Tk()
    root.geometry("500x150")
    root.title("Program 1 - Entry Widget")
    myGui = GUI_window(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    
