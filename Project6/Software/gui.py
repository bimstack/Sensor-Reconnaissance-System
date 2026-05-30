import contextlib
import sys
import serial
import numpy as np
import pyqtgraph.opengl as gl
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QTextEdit, QGridLayout, QLabel, QWidget
from pyqtgraph.Qt import QtCore, QtGui


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Set window properties
        self.setWindowTitle("Sensor Recon System")
        self.setGeometry(100, 100, 800, 600)

        # Create a central widget and set it as the main widget of the window
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)

        # Create a grid layout for the central widget
        grid_layout = QGridLayout(central_widget)

        # Add text box to display messages
        self.text_box = QTextEdit(self)
        self.text_box.setReadOnly(True)
        grid_layout.addWidget(self.text_box, 0, 0, 1, 2)

        # Add a label for the mapping status
        self.status_label = QLabel("Mapping not started")
        self.status_label.setAlignment(QtCore.Qt.AlignCenter)
        grid_layout.addWidget(self.status_label, 1, 0, 1, 2)

        # Add button to start mapping
        self.button = QPushButton("Start Mapping", self)
        self.button.setStyleSheet("background-color: #4CAF50; color: white;")
        self.button.clicked.connect(self.start_mapping)
        grid_layout.addWidget(self.button, 2, 0, 1, 2)

        # Add a GLViewWidget for 3D visualization
        self.view = gl.GLViewWidget()
        self.view.opts['distance'] = 20
        grid_layout.addWidget(self.view, 3, 0, 1, 2)

        # Add GLGridItems to show coordinate axes
        gx = gl.GLGridItem()
        gx.rotate(90, 0, 1, 0)
        gx.translate(-10, 0, 0)
        self.view.addItem(gx)

        gy = gl.GLGridItem()
        gy.rotate(90, 1, 0, 0)
        gy.translate(0, -10, 0)
        self.view.addItem(gy)

        gz = gl.GLGridItem()
        gz.translate(0, 0, -10)
        self.view.addItem(gz)

        # Use GLScatterPlotItem to display incoming data as points in 3D space
        self.scatter = gl.GLScatterPlotItem(size=0.5)
        self.scatter.setGLOptions('translucent')
        self.view.addItem(self.scatter)

    def start_mapping(self):
        # Establish serial communication with Arduino
        try:
            ser = serial.Serial('COM6', 9600)
            
        except serial.SerialException:
            self.text_box.append("Error: Failed to open serial port")
            return

        # Update status label and button text
        self.status_label.setText("Mapping in progress")
        self.button.setText("Stop Mapping")
        self.button.setStyleSheet("background-color: #f44336; color: white;")
        self.button.clicked.disconnect(self.start_mapping)
        self.button.clicked.connect(self.stop_mapping)
    
# Update GLScatterPlotItem with new data
    def update(self):
        line = self.ser.readline().decode('utf-8')
        data = line.split(',')
        if len(data) == 3:
            with contextlib.suppress(ValueError):
                x = float(data[0])
                y = float(data[1])
                z = float(data[2])
                color = QColor(int((x + 10)), int((y + 10) * 25.5), int((z + 10) * 25.5))
                self.scatter.setData(pos=np.array([[x, y, z]]), color=color)

    # Use a QTimer to periodically update the GLScatterPlotItem
    def start_mapping(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(0)

def stop_mapping(self):
    # Stop the QTimer and close the serial connection
    self.timer.stop()
    ser.close()

    # Reset the GLScatterPlotItem and update the status label and button text
    self.scatter.setData(pos=np.array([]), color=QColor(255, 255, 255, 0))
    self.status_label.setText("Mapping complete")
    self.button.setText("Start Mapping")
    self.button.setStyleSheet("background-color: #4CAF50; color: white;")
    self.button.clicked.disconnect(self.stop_mapping)
    self.button.clicked.connect(self.start_mapping)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
