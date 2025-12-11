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

        # Connects the add and remove buttons for the create_class page
        self.gui.add_student_button.clicked.connect(self.add_student_button)
        self.gui.remove_student_button.clicked.connect(self.remove_student_button)

        # Connects the view roster button
        self.gui.view_class_roster_button.clicked.connect(self.view_roster)

    def change_page_index(self, page): # Changes the stacked widgets according to index number
        self.gui.stackedWidget.setCurrentIndex(page)

    def student_name_input(self):
        student_name = self.gui.student_name_input.text().strip() # Gets the text input for student_name
        if student_name == "": # If the input is empty, it returns None
            return None
        else:
            return student_name
        # Notice: Due to the increasing amount of "tragedeigh" names in the world, this will not detect if the name has special characters or numbers

    def add_student_button(self): # Adds student's name to roster.csv and display error messages when applicable
        student_name = self.student_name_input()
        if student_name is None: # Output message if no name was entered
            self.gui.create_a_class_output_message.setText("Enter student's full name")
            return
        if self.does_student_exist(student_name): # Output message if the student's name is already in roster.csv
            self.gui.create_a_class_output_message.setText("Student already exists. If this student shares the exact same name as another student, please add an indicator as to which student is which.")
            return
        if self.does_student_exist == "File not found error": # Output message if roster.csv does not exist and the program was unable to create another roster.csv file for some reason
            self.gui.create_a_class_output_message.setText("Uh oh, something went terribly wrong! File: 'roster.csv' does not exist!")
            return
        else:
            self.csv_file_add_data(student_name)
            self.gui.create_a_class_output_message.setText(f"Student {student_name} has been added to the roster")
            self.gui.student_name_input.clear()

    def remove_student_button(self): # Removes student's name from roster.csv and display error messages when applicable
        student_name = self.student_name_input()
        if student_name is None:
            self.gui.create_a_class_output_message.setText("Enter student's full name")
            return
        if not self.does_student_exist(student_name):
            self.gui.create_a_class_output_message.setText("Student does not exist.")
            return
        if self.does_student_exist == "File not found error":  # Output message if roster.csv does not exist and the program was unable to create another roster.csv file for some reason
            self.gui.create_a_class_output_message.setText("Uh oh, something went terribly wrong! File: 'roster.csv' does not exist!")
        else:
            self.csv_file_remove_data(student_name)
            self.gui.create_a_class_output_message.setText(f"Student {student_name} has been removed from the roster")
            self.gui.student_name_input.clear()
            pass

    # Sobbing, this took me an hour to figure out
    def csv_file_remove_data(self, student_name): # Removes the row associated with removed student and rewrites roster.csv
        does_file_exists = os.path.exists("roster.csv")  # Checks if roster.csv file exists or not
        do_not_remove = []
        if not does_file_exists:
            self.gui.create_a_class_output_message.setText("Uh oh, something went terribly wrong! File: 'roster.csv' does not exist!")
        else:
            with open("roster.csv", "r", newline="") as roster:
                reader = csv.reader(roster)
                header = next(reader) # Should skip the header of the file
                for row in reader:
                    if row[0] != student_name:
                        do_not_remove.append(row)
        # While researching how to properly remove rows, I read that encoding in utf-8 helps prevent text corruption, especially with special characters
        with open("roster.csv", "w", newline="", encoding="utf-8") as roster:
            writer = csv.writer(roster)
            writer.writerow(header)
            writer.writerows(do_not_remove)

    def view_roster(self):
        displayed_names = []
        with open("roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            for row in reader:
                displayed_names.append(row["Name"])
        split_into_different_lines = "\n".join(displayed_names)
        self.gui.view_roster_info_label.setText(split_into_different_lines)

    # The functions below are static methods. These functions do not utilize objects bound by class Controller and are static.
    @staticmethod
    def does_student_exist(student_name):
        try:  # Opens roster.csv, skips the first line, then reads the first column for matching names
            with open("roster.csv", "r", newline="") as roster:
                reader = csv.reader(roster)
                for row in reader:
                    if len(row) >= 2 and row[0] == student_name:
                        return True
        except FileNotFoundError:  # Error in case the file does not exist, and the program was unable to create roster.csv for some reason
            return "File not found error"
        return False

    @staticmethod
    def csv_file_add_data(student_name):
        does_file_exists = os.path.exists("roster.csv") # Checks if roster.csv file exists or not
        with open ("roster.csv", "a", newline="") as roster:
            writer = csv.writer(roster)
            if not does_file_exists: # Should does_file_exist returns false, this will write the header of the new file that was just created.
                writer.writerow(["Student Name", "Test Score", "Grade"])
            writer.writerow([student_name, "", ""]) # Only writes student_name in the row