import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow, QStyle, QToolBar


class VentanaAccionesSincronizadas(QMainWindow):

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Acciones Sincronizadas - Menú y Toolbar")
    self.resize(600, 350)
    self.setMinimumSize(450, 250)

    self.etiqueta = QLabel(
        "Prueba las acciones desde el menú, la barra de herramientas o los"
        " atajos.",
        self,
    )
    self.etiqueta.setAlignment(Qt.AlignCenter)
    self.setCentralWidget(self.etiqueta)

    # Barra de estado para mostrar la ayuda contextual (statusTip)
    self.statusBar().showMessage("Listo")

    self.contador_titulos = 0

    # Iconos estándar del estilo actual de la aplicación
    icono_mensaje = self.style().standardIcon(QStyle.SP_MessageBoxInformation)
    icono_titulo = self.style().standardIcon(QStyle.SP_FileDialogDetailedView)
    icono_desactivar = self.style().standardIcon(QStyle.SP_BrowserStop)
    icono_reactivar = self.style().standardIcon(QStyle.SP_BrowserReload)

    # 1. Acción «Mostrar mensaje»
    self.accion_mensaje = QAction(icono_mensaje, "Mostrar mensaje", self)
    self.accion_mensaje.setShortcut(QKeySequence("Ctrl+M"))
    self.accion_mensaje.setToolTip("Muestra un mensaje en la consola (Ctrl+M)")
    self.accion_mensaje.setStatusTip(
        "Muestra un texto informativo en la consola."
    )
    self.accion_mensaje.triggered.connect(self.mostrar_mensaje)

    # 2. Acción «Cambiar título»
    self.accion_titulo = QAction(icono_titulo, "Cambiar título", self)
    self.accion_titulo.setShortcut(QKeySequence("Ctrl+L"))
    self.accion_titulo.setToolTip(
        "Cambia el título de la ventana (Ctrl+L)"
    )
    self.accion_titulo.setStatusTip("Modifica el título actual de la ventana.")
    self.accion_titulo.triggered.connect(self.cambiar_titulo)

    # 3. Acción «Desactivar acciones»
    self.accion_desactivar = QAction(
        icono_desactivar, "Desactivar acciones", self
    )
    self.accion_desactivar.setShortcut(QKeySequence("Ctrl+D"))
    self.accion_desactivar.setToolTip(
        "Deshabilita las dos primeras acciones (Ctrl+D)"
    )
    self.accion_desactivar.setStatusTip(
        "Desactiva «Mostrar mensaje» y «Cambiar título»."
    )
    self.accion_desactivar.triggered.connect(self.desactivar_acciones)

    # 4. Acción «Reactivar acciones»
    self.accion_reactivar = QAction(icono_reactivar, "Reactivar acciones", self)
    self.accion_reactivar.setShortcut(QKeySequence("Ctrl+R"))
    self.accion_reactivar.setToolTip(
        "Vuelve a habilitar las acciones (Ctrl+R)"
    )
    self.accion_reactivar.setStatusTip(
        "Reactiva «Mostrar mensaje» y «Cambiar título»."
    )
    self.accion_reactivar.triggered.connect(self.reactivar_acciones)

    # Incorporar las mismas instancias de QAction al menú
    barra_menu = self.menuBar()
    menu_acciones = barra_menu.addMenu("&Acciones")
    menu_acciones.addAction(self.accion_mensaje)
    menu_acciones.addAction(self.accion_titulo)
    menu_acciones.addSeparator()
    menu_acciones.addAction(self.accion_desactivar)
    menu_acciones.addAction(self.accion_reactivar)

    # Incorporar las mismas instancias de QAction a la barra de herramientas
    barra_herramientas = QToolBar("Barra principal", self)
    barra_herramientas.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
    barra_herramientas.addAction(self.accion_mensaje)
    barra_herramientas.addAction(self.accion_titulo)
    barra_herramientas.addSeparator()
    barra_herramientas.addAction(self.accion_desactivar)
    barra_herramientas.addAction(self.accion_reactivar)
    self.addToolBar(barra_herramientas)

    # Garantizar que «Reactivar acciones» siempre esté habilitada
    self.accion_reactivar.setEnabled(True)

  @Slot()
  def mostrar_mensaje(self):
    print("Mensaje ejecutado desde la acción sincronizada.")

  @Slot()
  def cambiar_titulo(self):
    self.contador_titulos = self.contador_titulos + 1
    nuevo_titulo = f"Ventana actualizada #{self.contador_titulos}"
    self.setWindowTitle(nuevo_titulo)
    print(f"Nuevo título: {nuevo_titulo}")

  @Slot()
  def desactivar_acciones(self):
    self.accion_mensaje.setEnabled(False)
    self.accion_titulo.setEnabled(False)
    self.accion_reactivar.setEnabled(True)
    print("Acciones «Mostrar mensaje» y «Cambiar título» desactivadas.")

  @Slot()
  def reactivar_acciones(self):
    self.accion_mensaje.setEnabled(True)
    self.accion_titulo.setEnabled(True)
    self.accion_reactivar.setEnabled(True)
    print("Acciones «Mostrar mensaje» y «Cambiar título» reactivadas.")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaAccionesSincronizadas()
  ventana.show()
  sys.exit(app.exec())