import sys
from PyQt6 import QtWidgets
from project_two_gui import GUI # Imports GUI from project_one_gui.py
#from project_one_logic import Controller

# This code was directly copied from project_one_main.py. Minimal changes will be made

def main():
    app = QtWidgets.QApplication(sys.argv)

    window = QtWidgets.QMainWindow()
    gui = GUI()
    gui.setupUi(window)  # Sets up the ui from project_one_gui.py

    #controller = Controller(gui)  # Shoved a brain into my monkey-rat program

    window.show()
    app.exec()

if __name__ == "__main__":
    main() # Runs GUI