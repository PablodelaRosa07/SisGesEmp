import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QComboBox, QMainWindow, QVBoxLayout, QWidget


class VentanaSelectorTecnologia(QMainWindow):

  def __init__(self):
    super().__init__()

    # Configuración inicial de la ventana
    self.setWindowTitle("Selecciona una tecnología")
    self.resize(400, 200)
    self.setMinimumSize(300, 150)

    widget_central = QWidget(self)
    layout = QVBoxLayout(widget_central)

    self.combo = QComboBox(self)

    self.combo.addItem("Java", "JAVA")
    self.combo.addItem("Python", "PY")
    self.combo.addItem("JavaScript", "JS")
    self.combo.addItem("TypeScript", "TS")
    self.combo.addItem("Kotlin", "KT")

    self.combo.setEditable(True)
    self.combo.setInsertPolicy(QComboBox.InsertAtBottom)

    layout.addWidget(self.combo)
    self.setCentralWidget(widget_central)

    self.combo.currentIndexChanged.connect(self.gestionar_cambio_tecnologia)

    self.actualizar_seleccion(self.combo.currentIndex())

  @Slot(int)
  def gestionar_cambio_tecnologia(self, index):
    """Método receptor que procesa el cambio de índice en el QComboBox."""
    if index >= 0:
      self.actualizar_seleccion(index)

  def actualizar_seleccion(self, index):
    """Obtiene los datos de la opción y actualiza la interfaz y consola."""
    texto_visible = self.combo.itemText(index)
    identificador = self.combo.itemData(index)

    if identificador is None:
      identificador = texto_visible.upper()

    self.setWindowTitle(f"Tecnología: {texto_visible}")

    print(
        f"[CONSOLA] Índice: {index} | Texto: {texto_visible} | Identificador:"
        f" {identificador}"
    )


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaSelectorTecnologia()
  ventana.show()
  sys.exit(app.exec())