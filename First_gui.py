'''
First PyQt5 (PySide5) app

Created by Phil J Sept 25

Note - no apparent distro for PySide 6 via pip - so cant install to use with Thonny, yet.

This will also run with Win11, assuming the PyQt5 lib files are installed with Thonny

resource - raspberrytips.com/pyqt-on-raspberry-pi

*****
      To begin run this script as is - after running the code, add comments to these
      uncommented lines (not the from or import), describing what happens
      
      Upload the completed code with comments to your github, provide the url in the DC Connect assignment box
*****
'''

from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
import sys



app = QApplication([])
win = QMainWindow()

#Now Uncomment this 2nd section and test - state what each line does with comments
win.setWindowTitle("A windows thing") ## names the window 'A windows thing'
win.resize(500, 500) ## resizes the window
win.move(400,200) ## moves the window to the set location


#Now uncomment this 3rd section and test - state what each line does with comments in these lines
label = QLabel("Some text", win) ### adds 'some text' inside the box
label.move(50, 100) ### controls where the text in the line above is located in the window

#Now uncomment the 4th section and test - state what each line does with comments in these lines
def clickMethod():
    print("Button clicked")

button = QPushButton("Click here", win) #### adds a button to push with 'click here' labed on the button
button.move(20,40) #### moves the button where specified in the window
button.clicked.connect(clickMethod) #### Registers the input off the button


win.show()

sys.exit(app.exec_())

