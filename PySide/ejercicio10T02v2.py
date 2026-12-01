from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QDial, QMainWindow
import sys


class VentanaVolumenDial(QMainWindow):

  def __init__(self):
    super().__init__()

    # Crear el QDial (control giratorio)
    self.dial = QDial(self)
    self.dial.setRange(0, 100)
    self.dial.setValue(50)

    # Opcional: mostrar marcas visibles alrededor de la rueda y permitir giro circular completo
    self.dial.setNotchesVisible(True)
    self.dial.setWrapping(False)

    self.setCentralWidget(self.dial)

    self.actualizar_volumen_dial(50)
    self.dial.valueChanged.connect(self.actualizar_volumen_dial)

  @Slot(int)
  def actualizar_volumen_dial(self, valor):
    self.setWindowTitle(f"Volumen (Dial): {valor}%")
    print(f"[CONSOLA - Dial] Nivel actualizado: {valor}%")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaVolumenDial()
  ventana.show()
  sys.exit(app.exec())