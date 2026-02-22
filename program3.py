# Program3.py
# this program is used to demonstrate the use of a checkboxes.
# Use the OK button to print to the idle screen the checkboxes have been selected
# hint have a look at the checkbutton_demo.py  CHECK THIS PROGRAMME !!!!!!!!!!

from tkinter import *

class GUI_window:

    def __init__(self, master):
        self.master = master

        # The programme needs to be amended to include a tick box widget with three tick boxes setup and variables
        # that will be used to determine which tick boxes have been ticked.
        # This value can be stored in a class variable and used elsewhere in the programme.
        # don't forget to pack the widget into the GUI!!!

        # Create two frames. One for the checkbuttons
        # and another for the regular Button widgets.
        self.top_frame = Frame(self.master)
        self.bottom_frame = Frame(self.master)

        self.buttonOK = Button(self.bottom_frame, text = "OK", command=self.processOK)
        self.buttonQuit = Button(self.bottom_frame, text = "Quit", bg = "red", fg = "yellow", command= self.master.destroy)
        self.buttonOK.pack(padx = 5, pady = 5, side= RIGHT)
        self.buttonQuit.pack(padx = 5, pady = 5, side= RIGHT)

        # Create three IntVar objects to use with
        # the Checkbuttons.
        self.cb_var1 = IntVar()
        self.cb_var2 = IntVar()
        self.cb_var3 = IntVar()
        
        # Set the intVar objects to 0.
        # SET THE INTVAR OBJECT TO ZERO IN ORDER TO CLEAR THE CHECKBOXES WHEN
        # THE PROGRAM STARTS

        
        # Create the Checkbutton widgets in the top_frame.
        # CREATE THE 3 CHECKBUTTON WIDGETS HERE FOR OPTION 1,2 AND 3
        

        # Pack the Checkbuttons.
        # PACK THE CHECKBUTTON WIDGETS HERE



        # Pack the frames.
        self.top_frame.pack()
        self.bottom_frame.pack()

    def processOK(self):
        # WRITE THE CODE HERE THAT INDICATES WHICH CHECKBOXES HAVE BEEN TICKED
        print("print something here")
        #This function needs to be changed to print somthing relevant here
              

def main():
    root = Tk()
    root.geometry("500x150")
    root.title("Program 3 - Tick Box Widget")
    myGui = GUI_window(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    
