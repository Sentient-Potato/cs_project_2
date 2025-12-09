# Created by: PyQt6 UI code generator 6.7.1
# This code was created in QT Designer then converted from .ui to .py



from PyQt6 import QtCore, QtGui, QtWidgets


class GUI(object):
    def setupUi(self, window):
        window.setObjectName("window")
        window.resize(640, 720)
        window.setMinimumSize(QtCore.QSize(640, 720))
        window.setMaximumSize(QtCore.QSize(640, 720))
        window.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.stackedWidget = QtWidgets.QStackedWidget(parent=window)
        self.stackedWidget.setGeometry(QtCore.QRect(0, 0, 640, 720))
        self.stackedWidget.setMinimumSize(QtCore.QSize(640, 720))
        self.stackedWidget.setMaximumSize(QtCore.QSize(640, 720))
        self.stackedWidget.setObjectName("stackedWidget")
        self.create_class_page = QtWidgets.QWidget()
        self.create_class_page.setObjectName("create_class_page")
        self.student_name_input = QtWidgets.QLineEdit(parent=self.create_class_page)
        self.student_name_input.setGeometry(QtCore.QRect(200, 230, 371, 30))
        self.student_name_input.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 5px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.student_name_input.setObjectName("student_name_input")
        self.class_name_input = QtWidgets.QLineEdit(parent=self.create_class_page)
        self.class_name_input.setGeometry(QtCore.QRect(200, 100, 371, 30))
        self.class_name_input.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 5px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.class_name_input.setObjectName("class_name_input")
        self.student_name_label = QtWidgets.QLabel(parent=self.create_class_page)
        self.student_name_label.setGeometry(QtCore.QRect(10, 230, 181, 30))
        self.student_name_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.student_name_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.student_name_label.setObjectName("student_name_label")
        self.class_name_label = QtWidgets.QLabel(parent=self.create_class_page)
        self.class_name_label.setGeometry(QtCore.QRect(10, 100, 141, 30))
        self.class_name_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.class_name_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.class_name_label.setObjectName("class_name_label")
        self.create_class_title_label = QtWidgets.QLabel(parent=self.create_class_page)
        self.create_class_title_label.setGeometry(QtCore.QRect(170, 10, 301, 41))
        self.create_class_title_label.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.create_class_title_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.create_class_title_label.setObjectName("create_class_title_label")
        self.add_student_button = QtWidgets.QPushButton(parent=self.create_class_page)
        self.add_student_button.setGeometry(QtCore.QRect(120, 280, 161, 41))
        self.add_student_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.add_student_button.setObjectName("add_student_button")
        self.create_a_class_output_message = QtWidgets.QLabel(parent=self.create_class_page)
        self.create_a_class_output_message.setGeometry(QtCore.QRect(70, 340, 501, 151))
        self.create_a_class_output_message.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.create_a_class_output_message.setText("")
        self.create_a_class_output_message.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.create_a_class_output_message.setObjectName("create_a_class_output_message")
        self.create_class_button = QtWidgets.QPushButton(parent=self.create_class_page)
        self.create_class_button.setGeometry(QtCore.QRect(260, 520, 131, 41))
        self.create_class_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.create_class_button.setObjectName("create_class_button")
        self.go_to_grader_button = QtWidgets.QPushButton(parent=self.create_class_page)
        self.go_to_grader_button.setGeometry(QtCore.QRect(490, 660, 131, 41))
        self.go_to_grader_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.go_to_grader_button.setObjectName("go_to_grader_button")
        self.view_class_roster_button = QtWidgets.QPushButton(parent=self.create_class_page)
        self.view_class_roster_button.setGeometry(QtCore.QRect(20, 520, 181, 41))
        self.view_class_roster_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_class_roster_button.setObjectName("view_class_roster_button")
        self.remove_student_button = QtWidgets.QPushButton(parent=self.create_class_page)
        self.remove_student_button.setGeometry(QtCore.QRect(360, 280, 161, 41))
        self.remove_student_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.remove_student_button.setObjectName("remove_student_button")
        self.view_class_roster_button_2 = QtWidgets.QPushButton(parent=self.create_class_page)
        self.view_class_roster_button_2.setGeometry(QtCore.QRect(440, 520, 181, 41))
        self.view_class_roster_button_2.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_class_roster_button_2.setObjectName("view_class_roster_button_2")
        self.existing_classes_dropbox = QtWidgets.QComboBox(parent=self.create_class_page)
        self.existing_classes_dropbox.setEnabled(True)
        self.existing_classes_dropbox.setGeometry(QtCore.QRect(430, 570, 201, 31))
        self.existing_classes_dropbox.setObjectName("existing_classes_dropbox")
        self.stackedWidget.addWidget(self.create_class_page)
        self.test_grader_page = QtWidgets.QWidget()
        self.test_grader_page.setObjectName("test_grader_page")
        self.test_grader_title_label = QtWidgets.QLabel(parent=self.test_grader_page)
        self.test_grader_title_label.setGeometry(QtCore.QRect(190, 10, 241, 41))
        self.test_grader_title_label.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.test_grader_title_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grader_title_label.setObjectName("test_grader_title_label")
        self.select_class_dropbox = QtWidgets.QComboBox(parent=self.test_grader_page)
        self.select_class_dropbox.setEnabled(True)
        self.select_class_dropbox.setGeometry(QtCore.QRect(220, 90, 321, 31))
        self.select_class_dropbox.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.select_class_dropbox.setObjectName("select_class_dropbox")
        self.select_class_to_grade_label = QtWidgets.QLabel(parent=self.test_grader_page)
        self.select_class_to_grade_label.setGeometry(QtCore.QRect(10, 90, 201, 30))
        self.select_class_to_grade_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.select_class_to_grade_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.select_class_to_grade_label.setObjectName("select_class_to_grade_label")
        self.go_to_create_class_button = QtWidgets.QPushButton(parent=self.test_grader_page)
        self.go_to_create_class_button.setGeometry(QtCore.QRect(430, 660, 191, 41))
        self.go_to_create_class_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.go_to_create_class_button.setObjectName("go_to_create_class_button")
        self.test_grader_student_name_label = QtWidgets.QLabel(parent=self.test_grader_page)
        self.test_grader_student_name_label.setGeometry(QtCore.QRect(210, 200, 221, 51))
        self.test_grader_student_name_label.setStyleSheet("font: 16pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.test_grader_student_name_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grader_student_name_label.setObjectName("test_grader_student_name_label")
        self.student_test_grade_label = QtWidgets.QLabel(parent=self.test_grader_page)
        self.student_test_grade_label.setGeometry(QtCore.QRect(10, 270, 211, 30))
        self.student_test_grade_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.student_test_grade_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.student_test_grade_label.setObjectName("student_test_grade_label")
        self.test_grade_input = QtWidgets.QLineEdit(parent=self.test_grader_page)
        self.test_grade_input.setGeometry(QtCore.QRect(230, 260, 61, 41))
        self.test_grade_input.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 5px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.test_grade_input.setText("")
        self.test_grade_input.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grade_input.setObjectName("test_grade_input")
        self.add_grade_button = QtWidgets.QPushButton(parent=self.test_grader_page)
        self.add_grade_button.setGeometry(QtCore.QRect(490, 260, 131, 41))
        self.add_grade_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.add_grade_button.setObjectName("add_grade_button")
        self.test_grader_output_message = QtWidgets.QLabel(parent=self.test_grader_page)
        self.test_grader_output_message.setGeometry(QtCore.QRect(70, 340, 501, 151))
        self.test_grader_output_message.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.test_grader_output_message.setText("")
        self.test_grader_output_message.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grader_output_message.setObjectName("test_grader_output_message")
        self.students_left_in_roster_label = QtWidgets.QLabel(parent=self.test_grader_page)
        self.students_left_in_roster_label.setGeometry(QtCore.QRect(0, 150, 281, 30))
        self.students_left_in_roster_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.students_left_in_roster_label.setText("")
        self.students_left_in_roster_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.students_left_in_roster_label.setObjectName("students_left_in_roster_label")
        self.clear_grades_button = QtWidgets.QPushButton(parent=self.test_grader_page)
        self.clear_grades_button.setGeometry(QtCore.QRect(60, 660, 141, 41))
        self.clear_grades_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.clear_grades_button.setObjectName("clear_grades_button")
        self.view_grades_button = QtWidgets.QPushButton(parent=self.test_grader_page)
        self.view_grades_button.setGeometry(QtCore.QRect(60, 510, 141, 41))
        self.view_grades_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_grades_button.setObjectName("view_grades_button")
        self.stackedWidget.addWidget(self.test_grader_page)
        self.view_roster_page = QtWidgets.QWidget()
        self.view_roster_page.setObjectName("view_roster_page")
        self.view_roster_info_label = QtWidgets.QLabel(parent=self.view_roster_page)
        self.view_roster_info_label.setGeometry(QtCore.QRect(70, 70, 501, 531))
        self.view_roster_info_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.view_roster_info_label.setText("")
        self.view_roster_info_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.view_roster_info_label.setObjectName("view_roster_info_label")
        self.view_roster_title_label = QtWidgets.QLabel(parent=self.view_roster_page)
        self.view_roster_title_label.setGeometry(QtCore.QRect(150, 10, 341, 41))
        self.view_roster_title_label.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.view_roster_title_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.view_roster_title_label.setObjectName("view_roster_title_label")
        self.view_roster_back_button = QtWidgets.QPushButton(parent=self.view_roster_page)
        self.view_roster_back_button.setGeometry(QtCore.QRect(490, 660, 131, 41))
        self.view_roster_back_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_roster_back_button.setObjectName("view_roster_back_button")
        self.stackedWidget.addWidget(self.view_roster_page)
        self.page = QtWidgets.QWidget()
        self.page.setObjectName("page")
        self.stackedWidget_2 = QtWidgets.QStackedWidget(parent=self.page)
        self.stackedWidget_2.setGeometry(QtCore.QRect(0, 0, 640, 720))
        self.stackedWidget_2.setMinimumSize(QtCore.QSize(640, 720))
        self.stackedWidget_2.setMaximumSize(QtCore.QSize(640, 720))
        self.stackedWidget_2.setObjectName("stackedWidget_2")
        self.create_class_page_4 = QtWidgets.QWidget()
        self.create_class_page_4.setObjectName("create_class_page_4")
        self.student_name_input_4 = QtWidgets.QLineEdit(parent=self.create_class_page_4)
        self.student_name_input_4.setGeometry(QtCore.QRect(200, 230, 371, 30))
        self.student_name_input_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 5px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.student_name_input_4.setObjectName("student_name_input_4")
        self.class_name_input_4 = QtWidgets.QLineEdit(parent=self.create_class_page_4)
        self.class_name_input_4.setGeometry(QtCore.QRect(200, 100, 371, 30))
        self.class_name_input_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 5px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.class_name_input_4.setObjectName("class_name_input_4")
        self.student_name_label_4 = QtWidgets.QLabel(parent=self.create_class_page_4)
        self.student_name_label_4.setGeometry(QtCore.QRect(10, 230, 181, 30))
        self.student_name_label_4.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.student_name_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.student_name_label_4.setObjectName("student_name_label_4")
        self.class_name_label_4 = QtWidgets.QLabel(parent=self.create_class_page_4)
        self.class_name_label_4.setGeometry(QtCore.QRect(10, 100, 141, 30))
        self.class_name_label_4.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.class_name_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.class_name_label_4.setObjectName("class_name_label_4")
        self.create_class_title_label_4 = QtWidgets.QLabel(parent=self.create_class_page_4)
        self.create_class_title_label_4.setGeometry(QtCore.QRect(170, 10, 301, 41))
        self.create_class_title_label_4.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.create_class_title_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.create_class_title_label_4.setObjectName("create_class_title_label_4")
        self.add_student_button_4 = QtWidgets.QPushButton(parent=self.create_class_page_4)
        self.add_student_button_4.setGeometry(QtCore.QRect(120, 280, 161, 41))
        self.add_student_button_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.add_student_button_4.setObjectName("add_student_button_4")
        self.create_a_class_output_message_4 = QtWidgets.QLabel(parent=self.create_class_page_4)
        self.create_a_class_output_message_4.setGeometry(QtCore.QRect(70, 340, 501, 151))
        self.create_a_class_output_message_4.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.create_a_class_output_message_4.setText("")
        self.create_a_class_output_message_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.create_a_class_output_message_4.setObjectName("create_a_class_output_message_4")
        self.create_class_button_4 = QtWidgets.QPushButton(parent=self.create_class_page_4)
        self.create_class_button_4.setGeometry(QtCore.QRect(260, 520, 131, 41))
        self.create_class_button_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.create_class_button_4.setObjectName("create_class_button_4")
        self.go_to_grader_button_5 = QtWidgets.QPushButton(parent=self.create_class_page_4)
        self.go_to_grader_button_5.setGeometry(QtCore.QRect(490, 660, 131, 41))
        self.go_to_grader_button_5.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.go_to_grader_button_5.setObjectName("go_to_grader_button_5")
        self.view_class_roster_button_7 = QtWidgets.QPushButton(parent=self.create_class_page_4)
        self.view_class_roster_button_7.setGeometry(QtCore.QRect(20, 520, 181, 41))
        self.view_class_roster_button_7.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_class_roster_button_7.setObjectName("view_class_roster_button_7")
        self.remove_student_button_4 = QtWidgets.QPushButton(parent=self.create_class_page_4)
        self.remove_student_button_4.setGeometry(QtCore.QRect(360, 280, 161, 41))
        self.remove_student_button_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.remove_student_button_4.setObjectName("remove_student_button_4")
        self.view_class_roster_button_8 = QtWidgets.QPushButton(parent=self.create_class_page_4)
        self.view_class_roster_button_8.setGeometry(QtCore.QRect(440, 520, 181, 41))
        self.view_class_roster_button_8.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_class_roster_button_8.setObjectName("view_class_roster_button_8")
        self.existing_classes_dropbox_4 = QtWidgets.QComboBox(parent=self.create_class_page_4)
        self.existing_classes_dropbox_4.setEnabled(True)
        self.existing_classes_dropbox_4.setGeometry(QtCore.QRect(430, 570, 201, 31))
        self.existing_classes_dropbox_4.setObjectName("existing_classes_dropbox_4")
        self.stackedWidget_2.addWidget(self.create_class_page_4)
        self.test_grader_page_3 = QtWidgets.QWidget()
        self.test_grader_page_3.setObjectName("test_grader_page_3")
        self.test_grader_title_label_4 = QtWidgets.QLabel(parent=self.test_grader_page_3)
        self.test_grader_title_label_4.setGeometry(QtCore.QRect(190, 10, 241, 41))
        self.test_grader_title_label_4.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.test_grader_title_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grader_title_label_4.setObjectName("test_grader_title_label_4")
        self.select_class_dropbox_4 = QtWidgets.QComboBox(parent=self.test_grader_page_3)
        self.select_class_dropbox_4.setEnabled(True)
        self.select_class_dropbox_4.setGeometry(QtCore.QRect(220, 90, 321, 31))
        self.select_class_dropbox_4.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.select_class_dropbox_4.setObjectName("select_class_dropbox_4")
        self.select_class_to_grade_label_4 = QtWidgets.QLabel(parent=self.test_grader_page_3)
        self.select_class_to_grade_label_4.setGeometry(QtCore.QRect(10, 90, 201, 30))
        self.select_class_to_grade_label_4.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.select_class_to_grade_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.select_class_to_grade_label_4.setObjectName("select_class_to_grade_label_4")
        self.go_to_create_class_button_3 = QtWidgets.QPushButton(parent=self.test_grader_page_3)
        self.go_to_create_class_button_3.setGeometry(QtCore.QRect(430, 660, 191, 41))
        self.go_to_create_class_button_3.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.go_to_create_class_button_3.setObjectName("go_to_create_class_button_3")
        self.test_grader_student_name_label_4 = QtWidgets.QLabel(parent=self.test_grader_page_3)
        self.test_grader_student_name_label_4.setGeometry(QtCore.QRect(210, 200, 221, 51))
        self.test_grader_student_name_label_4.setStyleSheet("font: 16pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.test_grader_student_name_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grader_student_name_label_4.setObjectName("test_grader_student_name_label_4")
        self.student_test_grade_label_4 = QtWidgets.QLabel(parent=self.test_grader_page_3)
        self.student_test_grade_label_4.setGeometry(QtCore.QRect(10, 270, 211, 30))
        self.student_test_grade_label_4.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.student_test_grade_label_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.student_test_grade_label_4.setObjectName("student_test_grade_label_4")
        self.test_grade_input_4 = QtWidgets.QLineEdit(parent=self.test_grader_page_3)
        self.test_grade_input_4.setGeometry(QtCore.QRect(230, 260, 61, 41))
        self.test_grade_input_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 5px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.test_grade_input_4.setText("")
        self.test_grade_input_4.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grade_input_4.setObjectName("test_grade_input_4")
        self.add_grade_button_4 = QtWidgets.QPushButton(parent=self.test_grader_page_3)
        self.add_grade_button_4.setGeometry(QtCore.QRect(490, 260, 131, 41))
        self.add_grade_button_4.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.add_grade_button_4.setObjectName("add_grade_button_4")
        self.test_grader_output_message_3 = QtWidgets.QLabel(parent=self.test_grader_page_3)
        self.test_grader_output_message_3.setGeometry(QtCore.QRect(70, 340, 501, 151))
        self.test_grader_output_message_3.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.test_grader_output_message_3.setText("")
        self.test_grader_output_message_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.test_grader_output_message_3.setObjectName("test_grader_output_message_3")
        self.students_left_in_roster_label_3 = QtWidgets.QLabel(parent=self.test_grader_page_3)
        self.students_left_in_roster_label_3.setGeometry(QtCore.QRect(0, 150, 281, 30))
        self.students_left_in_roster_label_3.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.students_left_in_roster_label_3.setText("")
        self.students_left_in_roster_label_3.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.students_left_in_roster_label_3.setObjectName("students_left_in_roster_label_3")
        self.clear_grades_button_3 = QtWidgets.QPushButton(parent=self.test_grader_page_3)
        self.clear_grades_button_3.setGeometry(QtCore.QRect(60, 660, 141, 41))
        self.clear_grades_button_3.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.clear_grades_button_3.setObjectName("clear_grades_button_3")
        self.view_grades_button_3 = QtWidgets.QPushButton(parent=self.test_grader_page_3)
        self.view_grades_button_3.setGeometry(QtCore.QRect(60, 510, 141, 41))
        self.view_grades_button_3.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_grades_button_3.setObjectName("view_grades_button_3")
        self.stackedWidget_2.addWidget(self.test_grader_page_3)
        self.view_class_grades_page = QtWidgets.QWidget()
        self.view_class_grades_page.setObjectName("view_class_grades_page")
        self.view_grades_info_label = QtWidgets.QLabel(parent=self.view_class_grades_page)
        self.view_grades_info_label.setGeometry(QtCore.QRect(70, 70, 501, 531))
        self.view_grades_info_label.setStyleSheet("font: 12pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.view_grades_info_label.setText("")
        self.view_grades_info_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.view_grades_info_label.setObjectName("view_grades_info_label")
        self.view_grades_title_label = QtWidgets.QLabel(parent=self.view_class_grades_page)
        self.view_grades_title_label.setGeometry(QtCore.QRect(150, 10, 341, 41))
        self.view_grades_title_label.setStyleSheet("font: 24pt \"MS Shell Dlg 2\";\n"
"color: rgb(0, 0, 0);")
        self.view_grades_title_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.view_grades_title_label.setObjectName("view_grades_title_label")
        self.view_grades_back_button = QtWidgets.QPushButton(parent=self.view_class_grades_page)
        self.view_grades_back_button.setGeometry(QtCore.QRect(490, 660, 131, 41))
        self.view_grades_back_button.setStyleSheet("background-color: rgb(255,255,255);\n"
"border: 2px solid rgb(0,0,0);\n"
"    border-radius: 15px;\n"
"color: rgb(0,0,0);\n"
"font: 12pt \"MS Shell Dlg 2\";\n"
"")
        self.view_grades_back_button.setObjectName("view_grades_back_button")
        self.stackedWidget_2.addWidget(self.view_class_grades_page)
        self.stackedWidget.addWidget(self.page)

        self.retranslateUi(window)
        self.stackedWidget.setCurrentIndex(0)
        self.stackedWidget_2.setCurrentIndex(2)
        QtCore.QMetaObject.connectSlotsByName(window)

    def retranslateUi(self, window):
        _translate = QtCore.QCoreApplication.translate
        window.setWindowTitle(_translate("window", "Project 2: Test Grader"))
        self.student_name_label.setText(_translate("window", "Student\'s Full Name"))
        self.class_name_label.setText(_translate("window", "Class Name"))
        self.create_class_title_label.setText(_translate("window", "Create a Class"))
        self.add_student_button.setText(_translate("window", "Add Student"))
        self.create_class_button.setText(_translate("window", "Create Class"))
        self.go_to_grader_button.setText(_translate("window", "Go to Grader"))
        self.view_class_roster_button.setText(_translate("window", "View Class Roster"))
        self.remove_student_button.setText(_translate("window", "Remove Student"))
        self.view_class_roster_button_2.setText(_translate("window", "Edit Existing Class"))
        self.test_grader_title_label.setText(_translate("window", "Test Grader"))
        self.select_class_to_grade_label.setText(_translate("window", "Select Class to Grade"))
        self.go_to_create_class_button.setText(_translate("window", "Go to Create Class"))
        self.test_grader_student_name_label.setText(_translate("window", "STUDENT NAME"))
        self.student_test_grade_label.setText(_translate("window", "Student\'s Test Grade"))
        self.add_grade_button.setText(_translate("window", "Add Grade"))
        self.clear_grades_button.setText(_translate("window", "Clear Grades"))
        self.view_grades_button.setText(_translate("window", "View Grades"))
        self.view_roster_title_label.setText(_translate("window", "View Class Roster"))
        self.view_roster_back_button.setText(_translate("window", "Back"))
        self.student_name_label_4.setText(_translate("window", "Student\'s Full Name"))
        self.class_name_label_4.setText(_translate("window", "Class Name"))
        self.create_class_title_label_4.setText(_translate("window", "Create a Class"))
        self.add_student_button_4.setText(_translate("window", "Add Student"))
        self.create_class_button_4.setText(_translate("window", "Create Class"))
        self.go_to_grader_button_5.setText(_translate("window", "Go to Grader"))
        self.view_class_roster_button_7.setText(_translate("window", "View Class Roster"))
        self.remove_student_button_4.setText(_translate("window", "Remove Student"))
        self.view_class_roster_button_8.setText(_translate("window", "Edit Existing Class"))
        self.test_grader_title_label_4.setText(_translate("window", "Test Grader"))
        self.select_class_to_grade_label_4.setText(_translate("window", "Select Class to Grade"))
        self.go_to_create_class_button_3.setText(_translate("window", "Go to Create Class"))
        self.test_grader_student_name_label_4.setText(_translate("window", "STUDENT NAME"))
        self.student_test_grade_label_4.setText(_translate("window", "Student\'s Test Grade"))
        self.add_grade_button_4.setText(_translate("window", "Add Grade"))
        self.clear_grades_button_3.setText(_translate("window", "Clear Grades"))
        self.view_grades_button_3.setText(_translate("window", "View Grades"))
        self.view_grades_title_label.setText(_translate("window", "View Class Grades"))
        self.view_grades_back_button.setText(_translate("window", "Back"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    window = QtWidgets.QWidget()
    ui = Ui_window()
    ui.setupUi(window)
    window.show()
    sys.exit(app.exec())