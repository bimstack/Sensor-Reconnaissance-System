import sys
import serial
import numpy as np
import pyqtgraph.opengl as gl
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QColor, QPalette
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QTextEdit, QCheckBox, QSlider
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sensor Recon System")
        self.setGeometry(100, 100, 800, 600)

        self.text_box = QTextEdit(self)
        self.text_box.setGeometry(50, 50, 700, 400)

        self.button = QPushButton("Start Mapping", self)
        self.button.setGeometry(300, 500, 200, 50)
        self.button.setStyleSheet("background-color: #4CAF50; color: white;")
        self.button.clicked.connect(self.start_mapping)

        self.checkbox = QCheckBox("Enable Auto-Rotate", self)
        self.checkbox.setGeometry(50, 480, 150, 20)
        self.checkbox.setChecked(False)
        self.checkbox.stateChanged.connect(self.toggle_auto_rotate)

        self.slider = QSlider(Qt.Horizontal, self)
        self.slider.setGeometry(650, 480, 100, 20)
        self.slider.setRange(0, 100)
        self.slider.setValue(50)
        self.slider.valueChanged.connect(self.adjust_point_size)

    # 3D Mapping Code
    def start_mapping(self):
        app = QApplication([])
        w = gl.GLViewWidget()
        w.opts['distance'] = 20
        w.show()

        # Three GLGridItems are added to the view, representing the three axes of a Cartesian coordinate system
        gx = gl.GLGridItem()
        gx.rotate(90, 0, 1, 0)
        gx.translate(-10, 0, 0)
        w.addItem(gx)

        gy = gl.GLGridItem()
        gy.rotate(90, 1, 0, 0)
        gy.translate(0, -10, 0)
        w.addItem(gy)

        gz = gl.GLGridItem()
        gz.translate(0, 0, -10)
        w.addItem(gz)

        # GLScatterPlotItem is used to display the incoming data as points in 3D space
        p = gl.GLScatterPlotItem(size=0.5)
        p.setGLOptions('translucent')
        w.addItem(p)

        ser = serial.Serial('COM5', 9600) # Serial communication is established with the Arduino

        auto_rotate_enabled = False
        rotation_speed = 1

        def update():
            nonlocal auto_rotate_enabled, rotation_speed
            line = ser.readline().decode('utf-8')
            data = line.split(',')
            if len(data) == 3:
                try:
                    x = float(data[0])
                    y = float(data[1])
                    z = float(data[2])
                    color = QColor(int((x + 10) * 25.5), int((y + 10) * 25.5), int((z + 10) * 25.5))
                    p.setData(pos=np.array([[x, y, z]]), color=color.getRgb())
                    if auto_rotate_enabled:
                        w.orbit(rotation_speed, 0)
                except:
                    pass

        # QTimer object is used to read data from the serial port and update GLScatterPlotItem with new data
        t = QTimer()
        t.timeout.connect(update)
        t.start(50)

        def toggle_auto_rotate(state):
            nonlocal auto_rotate_enabled
            auto_rotate_enabled = state == Qt.Checked

        def adjust_point_size(value):
            size = value / 20.0
            p.setSize(size)

        def toggle_auto_rotate(state):
            nonlocal auto_rotate_enabled
            auto_rotate_enabled = state == Qt.Checked

        def set_rotation_speed(value):
            nonlocal rotation_speed
            rotation_speed = value / 10

        checkbox_label = self.checkbox.text()
        checkbox_state = self.checkbox.isChecked()
        self.toggle_auto_rotate(checkbox_state)
        self.slider.setValue(50)
        self.slider_label = self.slider.value()
        self.set_rotation_speed(self.slider_label)

        self.checkbox.stateChanged.connect(self.toggle_auto_rotate)
        self.slider.valueChanged.connect(self.set_rotation_speed)

        sys.exit(app.exec_())


# Entry Point
if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
