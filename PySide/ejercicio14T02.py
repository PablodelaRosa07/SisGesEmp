import sys
from PySide6.QtCore import Slot
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


class VentanaConMenu(QMainWindow):

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Aplicación con Menú Archivo")
    self.resize(500, 300)
    self.setMinimumSize(350, 200)

    self.etiqueta = QLabel(
        "Usa el menú Archivo o los atajos (Ctrl+M, Ctrl+L, Ctrl+Q).", self
    )
    self.setCentralWidget(self.etiqueta)

    # Contador sencillo para alternar títulos de forma visible
    self.contador_titulos = 0

    # Crear la barra de menús y el menú «Archivo»
    barra_menu = self.menuBar()
    menu_archivo = barra_menu.addMenu("&Archivo")

    # 1. Acción «Mostrar mensaje» con atajo Ctrl+M
    self.accion_mostrar_mensaje = QAction("Mostrar mensaje", self)
    self.accion_mostrar_mensaje.setShortcut(QKeySequence("Ctrl+M"))
    self.accion_mostrar_mensaje.triggered.connect(self.mostrar_mensaje)
    menu_archivo.addAction(self.accion_mostrar_mensaje)

    # 2. Acción «Cambiar título» con atajo Ctrl+L
    self.accion_cambiar_titulo = QAction("Cambiar título", self)
    self.accion_cambiar_titulo.setShortcut(QKeySequence("Ctrl+L"))
    self.accion_cambiar_titulo.triggered.connect(self.cambiar_titulo)
    menu_archivo.addAction(self.accion_cambiar_titulo)

    # Separador antes de «Salir»
    menu_archivo.addSeparator()

    # 3. Acción «Salir» con atajo Ctrl+Q
    self.accion_salir = QAction("Salir", self)
    self.accion_salir.setShortcut(QKeySequence("Ctrl+Q"))
    self.accion_salir.triggered.connect(self.close)
    menu_archivo.addAction(self.accion_salir)

  @Slot()
  def mostrar_mensaje(self):
    print("Hola desde el menú")

  @Slot()
  def cambiar_titulo(self):
    self.contador_titulos = self.contador_titulos + 1
    nuevo_titulo = f"Título modificado #{self.contador_titulos}"
    self.setWindowTitle(nuevo_titulo)
    print(f"Título actualizado a: {nuevo_titulo}")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaConMenu()
  ventana.show()
  sys.exit(app.exec())