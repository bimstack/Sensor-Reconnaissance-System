from os import name
import sys
from PyQt5 import QtWidgets, QtGui, uic
import serial
from PyQt5.QtCore import QtCore
from PyQt5.QtGui import QtGui
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QFileDialog, Ui_MainWindow

class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setupUi(self)

        # Connect the buttons to their respective methods
        self.start_button.clicked.connect(self.start_mapping)
        self.stop_button.clicked.connect(self.stop_mapping)
        self.save_button.clicked.connect(self.save_mapping)
        self.open_button.clicked.connect(self.open_mapping)

        # Initialize the QTimer and set the interval to 500ms
        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_text)

        # Initialize the serial port
        self.ser = serial.Serial()

    def start_mapping(self):
        # Enable the stop button and disable the start button
        self.stop_button.setEnabled(True)
        self.start_button.setDisabled(True)

        # Enable the save and open buttons
        self.save_button.setEnabled(True)
        self.open_button.setEnabled(True)

        # Clear the text box and update the status bar and button text
        self.text_box.clear()
        self.status_bar.showMessage("Mapping in progress...")
        self.start_button.setText("Mapping in progress...")
        self.start_button.setStyleSheet("background-color: #f44336; color: white;")

        # Start the QTimer and send the start signal to the Arduino
        self.timer.start()
        self.ser.write(b'start')

    def stop_mapping(self):
        # Disable the stop button and enable the start button
        self.stop_button.setDisabled(True)
        self.start_button.setEnabled(True)

        # Update the status bar and button text
        self.status_bar.showMessage("Mapping stopped.")
        self.start_button.setText("Start Mapping")
        self.start_button.setStyleSheet("background-color: #4CAF50; color: white;")

        # Stop the QTimer and send the stop signal to the Arduino
        self.timer.stop()
        self.ser.write(b'stop')

    def save_mapping(self):
        # Open a file dialog to choose the save location and filename
        file_path, _ = QtWidgets.QFileDialog.getSaveFileName(self, "Save Mapping File", "", "Text Files (*.txt)")

        # If a filename was selected
        if file_path:
            # Open the file and write the text from the text box to it
            with open(file_path, "w") as f:
                f.write(self.text_box.toPlainText())

            # Update the status bar and show a success message box
            self.status_bar.showMessage(f"Mapping saved to {file_path}")
            QtWidgets.QMessageBox.information(self, "Mapping Saved", f"Mapping saved to {file_path}")

    def open_mapping(self):
        # Open a file dialog to choose the mapping file to open
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Open Mapping File", "", "Text Files (*.txt)")

        # If a file was selected
        if file_path:
            # Open the file and read the text from it
            with open(file_path, "r") as f:
                mapping_text = f.read()

            # Display the text in the text box and update the status bar
            self.text_box.setPlainText(mapping_text)
            self.status_bar.showMessage(f"Mapping opened from {file_path}")

        def update_text(self):
            # Read a line of text from the serial port
            data = self.ser.readline().decode().strip()

            # If the line is not empty, append it to the text box and scroll to the bottom
            if data:
                self.text_box.append(data)
                self.text_box.moveCursor(QtGui.QTextCursor.End)




def start_mapping(self):
    # Enable the stop button and disable the start button
    self.stop_button.setEnabled(True)
    self.start_button.setDisabled(True)

    # Enable the save and open buttons
    self.save_button.setEnabled(True)
    self.open_button.setEnabled(True)

    # Clear the text box and update the status bar and button text
    self.text_box.clear()
    self.status_bar.showMessage("Mapping in progress...")
    self.start_button.setText("Mapping in progress...")
    self.start_button.setStyleSheet("background-color: #f44336; color: white;")

    # Start the QTimer and send the start signal to the Arduino
    self.timer.start()
    self.ser.write(b'start')

def stop_mapping(self):
    # Disable the stop button and enable the start button
    self.stop_button.setDisabled(True)
    self.start_button.setEnabled(True)

    # Disable the save and open buttons if no text has been added
    if not self.text_box.toPlainText():
        self.save_button.setDisabled(True)
        self.open_button.setDisabled(True)

    # Update the status bar and button text
    self.status_bar.showMessage("Mapping stopped")
    self.start_button.setText("Start Mapping")
    self.start_button.setStyleSheet("")

    # Stop the QTimer and send the stop signal to the Arduino
    self.timer.stop()
    self.ser.write(b'stop')

def save_mapping(self):
    # Open a file dialog to choose the save location and filename
    file_path, _ = QtWidgets.QFileDialog.getSaveFileName(self, "Save Mapping File", "", "Text Files (*.txt)")

    # If a filename was selected
    if file_path:
        # Open the file and write the text from the text box to it
        with open(file_path, "w") as f:
            f.write(self.text_box.toPlainText())

        # Update the status bar and show a success message box
        self.status_bar.showMessage(f"Mapping saved to {file_path}")
        QtWidgets.QMessageBox.information(self, "Mapping Saved", f"Mapping saved to {file_path}")

def open_mapping(self):
    # Open a file dialog to choose the mapping file
    file_path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Open Mapping File", "", "Text Files (*.txt)")

    # If a file was selected
    if file_path:
        # Open the file and read the contents into the text box
        with open(file_path, "r") as f:
            self.text_box.setPlainText(f.read())

        # Update the status bar and show a success message box
        self.status_bar.showMessage(f"Mapping opened from {file_path}")
        QtWidgets.QMessageBox.information(self, "Mapping Opened", f"Mapping opened from {file_path}")
        

if name == "main":
    app = QtWidgets.QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec_())