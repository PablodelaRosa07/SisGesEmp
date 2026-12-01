import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication,
    QDockWidget,
    QLabel,
    QMainWindow,
    QStyle,
    QTextEdit,
    QToolBar,
)


class EspacioTrabajoDock(QMainWindow):

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Espacio de Trabajo con Paneles Acoplables")
    self.resize(900, 600)
    self.setMinimumSize(650, 400)

    # 1. Widget central de la ventana principal
    self.area_central = QTextEdit(self)
    self.area_central.setPlaceholderText(
        "Área principal de trabajo del proyecto..."
    )
    self.setCentralWidget(self.area_central)

    # 2. Panel «Notas» a la izquierda: sin movimiento, cierre ni flotación
    self.dock_notas = QDockWidget("Notas", self)
    contenido_notas = QTextEdit(self.dock_notas)
    contenido_notas.setPlaceholderText("Notas rápidas...")
    self.dock_notas.setWidget(contenido_notas)
    self.dock_notas.setFeatures(QDockWidget.NoDockWidgetFeatures)
    self.addDockWidget(Qt.LeftDockWidgetArea, self.dock_notas)

    # 3. Panel «Estado» a la derecha: permite moverse y hacerse flotante (sin cierre)
    self.dock_estado = QDockWidget("Estado", self)
    contenido_estado = QLabel("Estado del proyecto: En desarrollo", self.dock_estado)
    contenido_estado.setAlignment(Qt.AlignCenter)
    self.dock_estado.setWidget(contenido_estado)
    self.dock_estado.setFeatures(
        QDockWidget.DockWidgetMovable | QDockWidget.DockWidgetFloatable
    )
    self.addDockWidget(Qt.RightDockWidgetArea, self.dock_estado)

    # 4. Panel «Ayuda» abajo: permite moverse, hacerse flotante y cerrarse
    self.dock_ayuda = QDockWidget("Ayuda", self)
    contenido_ayuda = QLabel(
        "Atajos útiles: usa el menú Ver para mostrar u ocultar paneles.",
        self.dock_ayuda,
    )
    contenido_ayuda.setAlignment(Qt.AlignCenter)
    self.dock_ayuda.setWidget(contenido_ayuda)
    self.dock_ayuda.setFeatures(
        QDockWidget.DockWidgetMovable
        | QDockWidget.DockWidgetFloatable
        | QDockWidget.DockWidgetClosable
    )
    self.addDockWidget(Qt.BottomDockWidgetArea, self.dock_ayuda)

    # 5. Menú «Ver» con acciones para mostrar u ocultar los paneles
    menu_ver = self.menuBar().addMenu("&Ver")
    menu_ver.addAction(self.dock_notas.toggleViewAction())
    menu_ver.addAction(self.dock_estado.toggleViewAction())
    menu_ver.addAction(self.dock_ayuda.toggleViewAction())

    # 6. Barra de herramientas con una acción
    barra_herramientas = QToolBar("Herramientas", self)
    barra_herramientas.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
    icono_info = self.style().standardIcon(QStyle.SP_MessageBoxInformation)
    accion_resumen = QAction(icono_info, "Resumen", self)
    accion_resumen.triggered.connect(self.mostrar_resumen_estado)
    barra_herramientas.addAction(accion_resumen)
    self.addToolBar(barra_herramientas)

    # 7. Mensaje inicial en la barra de estado
    self.statusBar().showMessage("Espacio de trabajo preparado")

  @Slot()
  def mostrar_resumen_estado(self):
    mensaje = (
        f"Notas visible: {self.dock_notas.isVisible()} | "
        f"Estado visible: {self.dock_estado.isVisible()} | "
        f"Ayuda visible: {self.dock_ayuda.isVisible()}"
    )
    self.statusBar().showMessage(mensaje, 4000)


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = EspacioTrabajoDock()
  ventana.show()
  sys.exit(app.exec())