import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QSlider


class VentanaVolumenSlider(QMainWindow):

  def __init__(self):
    super().__init__()

    self.slider = QSlider(Qt.Horizontal, self)

    self.slider.setRange(0, 100)

    self.slider.setValue(50)

    self.setCentralWidget(self.slider)

    self.actualizar_volumen(50)

    self.slider.valueChanged.connect(self.actualizar_volumen)

  @Slot(int)
  def actualizar_volumen(self, valor):
    """Actualiza el título con el porcentaje y registra el cambio en consola."""
    self.setWindowTitle(f"Volumen: {valor}%")

    print(f"[CONSOLA] Nivel de volumen actualizado: {valor}%")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaVolumenSlider()
  ventana.show()
  sys.exit(app.exec())