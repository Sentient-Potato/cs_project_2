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

        # Sets up the combo box
        self.gui.student_names_combo_box.currentTextChanged.connect(self.update_student_name_label)
        self.student_name_box()

        # Connects the add grade button
        self.gui.add_grade_button.clicked.connect(self.add_grade)

        # Connects the clear grades button
        self.gui.clear_grades_button.clicked.connect(self.clear_scores_and_grades)

        # Connects the view grades button
        self.gui.view_grades_button.clicked.connect(self.displays_grades)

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
        if self.does_student_exist(student_name) == "File not found error": # Output message if roster.csv does not exist and the program was unable to create another roster.csv file for some reason
            self.gui.create_a_class_output_message.setText("Uh oh, something went terribly wrong! File: 'roster.csv' does not exist!")
            return
        else:
            self.csv_file_add_data(student_name)
            self.gui.create_a_class_output_message.setText(f"Student {student_name} has been added to the roster")
            self.gui.student_names_combo_box.addItem(student_name)
            self.gui.student_name_input.clear()

    def remove_student_button(self): # Removes student's name from roster.csv and display error messages when applicable
        student_name = self.student_name_input()
        if student_name is None:
            self.gui.create_a_class_output_message.setText("Enter student's full name")
            return
        if not self.does_student_exist(student_name):
            self.gui.create_a_class_output_message.setText("Student does not exist.")
            return
        if self.does_student_exist(student_name) == "File not found error":  # Output message if roster.csv does not exist and the program was unable to create another roster.csv file for some reason
            self.gui.create_a_class_output_message.setText("Uh oh, something went terribly wrong! File: 'roster.csv' does not exist!")
        else:
            self.csv_file_remove_data(student_name)
            self.gui.create_a_class_output_message.setText(f"Student {student_name} has been removed from the roster")
            student_removal_combo_box = self.gui.student_names_combo_box.findText(student_name)
            if student_removal_combo_box != -1:
                self.gui.student_names_combo_box.removeItem(student_removal_combo_box)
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

    def view_roster(self): # List out all names in roster on view_roster page. One name per line
        displayed_names = []
        with open("roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            for row in reader:
                displayed_names.append(row["Name"])
        displayed_line = "\n".join(displayed_names)
        self.gui.view_roster_info_label.setText(displayed_line)

    def get_test_score(self): # Gets test score input and checks for errors accordingly. Otherwise, returns the test score
        test_score = self.gui.test_grade_input.text().strip()

        if test_score == "":
            return None, "Empty"
        if not test_score.isdigit():
            return None, "String"
        if test_score.isdigit() and (int(test_score) > 100 or int(test_score) < 0):
            return None, "Value"

        return int(test_score), None

    def add_grade(self): # Adds test score to selected student and raises errors when appropriate
        test_score, test_error = self.get_test_score()

        if test_error == "Empty":
            self.gui.test_grader_output_message.setText("No grade was entered")
            return
        if test_error == "String":
            self.gui.test_grader_output_message.setText("Please enter a whole number")
            return
        if test_error == "Value":
            self.gui.test_grader_output_message.setText("Please a number between 0 and 100")
            return
        else:
            selected_student = self.gui.student_names_combo_box.currentText()

            with open("roster.csv", "r", newline="", encoding="utf-8") as roster:
                reader = list(csv.DictReader(roster))
            for row in reader:
                if row["Name"] == selected_student:
                    row["Test Score"] = str(test_score)

            with open("roster.csv", "w", newline="", encoding="utf-8") as roster:
                writer = csv.DictWriter(roster, fieldnames=["Name", "Test Score", "Grade"])
                writer.writeheader()
                writer.writerows(reader)

            self.grade_student() # Should update the entire roster grades if there is a new best score

            self.gui.test_grader_output_message.setText(f"Test score of {test_score} has been added for {selected_student}")
            self.gui.test_grade_input.clear()

    def grade_student(self): # Will grade ALL students in roster.csv when called
        best_score = self.get_best_score()

        with open("roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            rows = list(reader)
            fieldnames = reader.fieldnames

        for row in rows:
            score = row["Test Score"].strip()
            if score != "":
                try:
                    score = int(score)
                    row["Grade"] = self.score_grading(score, best_score)
                except ValueError:
                    row["Grade"] = ""

        with open("roster.csv", "w", newline="", encoding="utf-8") as roster:
            writer = csv.DictWriter(roster, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def clear_scores_and_grades(self):
        with open("roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            rows = list(reader)
            fieldnames = reader.fieldnames

        for row in rows:
            row["Test Score"] = ""
            row["Grade"] = ""

        with open("roster.csv", "w", newline="", encoding="utf-8") as roster:
            writer = csv.DictWriter(roster, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        self.gui.test_grader_output_message.setText(f"All test scores and grades have been cleared")

    def displays_grades(self): # Shows the grades and sets them up in the label
        lines = []
        with open(f"roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            for row in reader:
                name = row.get("Name", "")
                score = row.get("Test Score", "")
                if score == "":
                    score = "N/A"
                grade = row.get("Grade", "")
                if grade == "":
                    grade = "N/A"
                lines.append(f"{name}, Score: {score} - Grade: {grade}")
        displayed_line = "\n".join(lines)
        self.gui.view_grades_info_label.setText(displayed_line)

    """
    NOTICE: The code related to changing the label according to what the combo box selection is was made with the help of
    AI. I was unable to find good references that I understood that did what I wanted. 
    Adding names to combo box was made with references from: https://www.pythonguis.com/docs/qcombobox/
    """
    def student_name_box(self):
        self.gui.student_names_combo_box.clear()

        if not os.path.exists('roster.csv'):
            return

        with open("roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            for row in reader:
                self.gui.student_names_combo_box.addItem(row["Name"])

        if self.gui.student_names_combo_box.count() > 0:
            self.update_student_name_label(self.gui.student_names_combo_box.currentText())

    def update_student_name_label(self, name):
        self.gui.test_grader_student_name_label.setText(name)

    # The functions below are static methods. These functions do not utilize objects bound by class Controller and are static.
    @staticmethod
    def does_student_exist(student_name): # Checks if a student with the same name is already in csv file or not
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
    def csv_file_add_data(student_name): # Adds student data to roster.csv
        does_file_exists = os.path.exists("roster.csv") # Checks if roster.csv file exists or not
        with open ("roster.csv", "a", newline="") as roster:
            writer = csv.writer(roster)
            if not does_file_exists: # Should does_file_exist returns false, this will write the header of the new file that was just created.
                writer.writerow(["Name", "Test Score", "Grade"])
            writer.writerow([student_name, "", ""]) # Only writes student_name in the row

    @staticmethod
    def score_grading(score, best_score): # This function was taken directly from my code submitted for lab 2. It is the grading system used for lab 2
        if best_score is None:
            return None
        else:
            if score >= best_score - 10:
                grade = "A"
            elif score >= best_score - 20:
                grade = "B"
            elif score >= best_score - 30:
                grade = "C"
            elif score >= best_score - 40:
                grade = "D"
            else:
                grade = "F"
        return grade

    @staticmethod
    def get_best_score(): # Goes through roster.csv Test Score column, then returns the highest value
        test_scores = set()

        with open(f"roster.csv", "r", newline="", encoding="utf-8") as roster:
            reader = csv.DictReader(roster)
            for row in reader:
                value = row["Test Score"]
                if value != "":
                    try:
                        test_scores.add(int(value))
                    except ValueError:
                        pass

        if not test_scores: # If there are no test scores available, nothing will be returned
            return None

        return max(test_scores)