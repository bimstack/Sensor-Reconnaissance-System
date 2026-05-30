import serial
import pyqtgraph.opengl as gl
from pyqtgraph.Qt import QtCore, QtGui
import numpy as np

app = QtGui.QApplication([])
w = gl.GLViewWidget()
w.opts['distance'] = 20
w.show()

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

p = gl.GLScatterPlotItem(size=0.1)
w.addItem(p)

ser = serial.Serial('COM5', 9600) # Replace 'COM5' with the port your Arduino is connected to

def update():
    line = ser.readline().decode('utf-8')
    data = line.split(',')
    if len(data) == 3:
        try:
            x = float(data[0])
            y = float(data[1])
            z = float(data[2])
            p.setData(pos=np.array([[x, y, z]]), color=(1.0, 1.0, 1.0, 1.0))
        except:
            pass

t = QtCore.QTimer()
t.timeout.connect(update)
t.start(50)

if __name__ == '__main__':
    import sys
    if (sys.flags.interactive != 1) or not hasattr(QtCore, 'PYQT_VERSION'):
        QtGui.QApplication.instance().exec_()
