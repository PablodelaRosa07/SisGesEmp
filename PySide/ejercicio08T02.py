import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QSpinBox


class VentanaParticipantes(QMainWindow):

  def __init__(self):
    super().__init__()

    self.spinbox = QSpinBox(self)

    self.spinbox.setRange(1, 30)

    self.spinbox.setValue(15)

    self.spinbox.setSuffix(" personas")

    self.setCentralWidget(self.spinbox)

    self.actualizar_titulo(self.spinbox.value())

    self.spinbox.valueChanged.connect(self.actualizar_titulo)

  @Slot(int)
  def actualizar_titulo(self, valor):
    """Actualiza el título de la ventana y registra el cambio en consola."""
    self.setWindowTitle(f"Participantes del curso: {valor}")

    print(f"[CONSOLA] Número de participantes actualizado: {valor}")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaParticipantes()
  ventana.show()
  sys.exit(app.exec())