import sys
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import numpy as np
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget

class MainWindow(QMainWindow):
    def __init__(self, x, y):
        super().__init__()
        self.setWindowTitle("Задача номер один строение графиков")
        self.resize(900, 700)

        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)
        Layout = QVBoxLayout(centralWidget)
        
        self.figure = Figure(figsize=(5, 4), dpi=(100))
        self.canvas = FigureCanvas(self.figure)
        
        Layout.addWidget(self.canvas)

        self.create_plot(x, y)

    def create_plot(self, x, y_list):
        self.figure.clear()
        count=0
        ax = self.figure.add_subplot(111)
        for item in y_list:
            count+=1
            ax.plot(x, item, label=f"Функция {count}")

        ax.set_xlabel("Ось OX")
        ax.set_ylabel("Ось OY")

        ax.set_title("График №1")
        ax.legend()
        ax.grid(True)
        
        ax.relim()
        ax.autoscale_view()

        self.canvas.draw()



def main():
    x = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    y1 = [14, 8, 4, 1.5, 0, 1.5, 4, 12, 14]
    y2 = [1, 2, 3, 4, 5, 0, 7, 8, 12]
    y3 = [14, 8, 4, 1.5, 0, 1.5, 8, 8, 14]
    y_list = [y1, y2, y3]
    app = QApplication(sys.argv)
    window1 = MainWindow(x, y_list)
    window1.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()
