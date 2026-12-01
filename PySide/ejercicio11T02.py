import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QProgressBar,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class SimuladorProgreso(QMainWindow):

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Simulador Visual de Progreso")
    self.resize(450, 200)
    self.setMinimumSize(350, 150)

    self.deslizador = QSlider(Qt.Horizontal, self)
    self.deslizador.setRange(0, 100)

    self.progreso = QProgressBar(self)
    self.progreso.setRange(0, 100)

    self.deslizador.setValue(0)
    self.progreso.setValue(0)

    self.progreso.setFormat("Progreso: %p%")

    self.deslizador.valueChanged.connect(self.progreso.setValue)

    central = QWidget()
    layout = QVBoxLayout(central)

    layout.addWidget(self.deslizador)
    layout.addWidget(self.progreso)

    self.setCentralWidget(central)


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = SimuladorProgreso()
  ventana.show()
  sys.exit(app.exec())