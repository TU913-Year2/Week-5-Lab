# Program2.py
# this program is used to demonstrate the use of a radio button.
# Use the OK button to print to the idle screen the radio button that has been selected

from tkinter import *

class GUI_window:

    def __init__(self, master):
        self.master = master

        # The programme needs to be amended to include a radio button widget with three radio buttons setup and a variable
        # that will be used to determine which radio button has been selected from the radio button widget.
        # This value can be stored in a class variable and used elsewhere in the programme.
        # don't forget to pack the widget into the GUI!!!

        self.buttonOK = Button(self.master, text = "OK", command=self.processOK)
        self.buttonQuit = Button(self.master, text = "Quit", bg = "red", fg = "yellow", command= self.master.destroy)
        self.buttonOK.pack(padx = 5, pady = 5, side= RIGHT)
        self.buttonQuit.pack(padx = 5, pady = 5, side= RIGHT)

    def processOK(self):
        print("print something here")
        #This function needs to be changed to print somthing relevant here
              

def main():
    root = Tk()
    root.geometry("300x150")
    root.title("Program 2 - Radio Button Widget")
    myGui = GUI_window(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    
