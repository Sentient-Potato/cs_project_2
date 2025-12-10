# The imports have been copied from project_one and pasted here. Any edits to the imports will be noted.

import csv
import os
from PyQt6 import QtCore, QtWidgets

class Controller: # The brain
    def __init__(self, gui):
        self.gui = gui

        # Connects the buttons that navigate the stacked widgets
        self.gui.go_to_grader_button.clicked.connect(lambda: self.change_page_index(1))
        self.gui.go_to_create_class_button.clicked.connect(lambda: self.change_page_index(0))
        self.gui.view_class_roster_button.clicked.connect(lambda: self.change_page_index(2))
        self.gui.view_grades_button.clicked.connect(lambda: self.change_page_index(3))
        self.gui.view_roster_back_button.clicked.connect(lambda: self.change_page_index(0))
        self.gui.view_grades_back_button.clicked.connect(lambda: self.change_page_index(1))

    def change_page_index(self, page): # Changes the stacked widgets according to index number
        self.gui.stackedWidget.setCurrentIndex(page)