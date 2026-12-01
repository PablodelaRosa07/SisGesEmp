import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class VentanaGestionTarea(QMainWindow):

  def __init__(self):
    super().__init__()

    self.estado_tarea = "Pendiente"
    self.setWindowTitle(f"Gestión de Tarea — Estado: {self.estado_tarea}")
    self.resize(480, 230)
    self.setMinimumSize(340, 180)

    contenedor = QWidget(self)
    layout = QVBoxLayout(contenedor)

    self.etiqueta_estado = QLabel(
        f"Estado actual de la tarea: {self.estado_tarea}", self
    )
    self.etiqueta_estado.setAlignment(Qt.AlignCenter)

    self.boton_gestionar = QPushButton("Gestionar tarea", self)
    self.boton_gestionar.clicked.connect(self.gestionar_tarea)

    layout.addWidget(self.etiqueta_estado)
    layout.addWidget(self.boton_gestionar)
    self.setCentralWidget(contenedor)

  @Slot()
  def gestionar_tarea(self):
    mensaje = QMessageBox(self)
    mensaje.setWindowTitle("Decidir acción sobre la tarea")
    mensaje.setText("¿Qué deseas hacer con la tarea actual?")
    mensaje.setIcon(QMessageBox.Question)

    # Incorporar los tres botones mediante addButton()
    boton_completar = mensaje.addButton(
        "Completar", QMessageBox.AcceptRole
    )
    boton_posponer = mensaje.addButton(
        "Posponer", QMessageBox.ActionRole
    )
    boton_mantener = mensaje.addButton(
        "Mantener sin cambios", QMessageBox.RejectRole
    )

    # Configurar «Mantener sin cambios» como opción de cancelación (Esc / cierre)
    mensaje.setEscapeButton(boton_mantener)

    mensaje.exec()

    # Identificar la opción seleccionada mediante clickedButton()
    boton_pulsado = mensaje.clickedButton()

    if boton_pulsado == boton_completar:
      self.estado_tarea = "Tarea completada"
    elif boton_pulsado == boton_posponer:
      self.estado_tarea = "Tarea pospuesta"
    else:
      # Incluye pulsar «Mantener sin cambios», Esc o cerrar el diálogo con la X
      self.estado_tarea = "Sin cambios"

    self.etiqueta_estado.setText(f"Estado actual de la tarea: {self.estado_tarea}")
    self.setWindowTitle(f"Gestión de Tarea — Estado: {self.estado_tarea}")
    print(f"[CONSOLA] Resultado: {self.estado_tarea}")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaGestionTarea()
  ventana.show()
  sys.exit(app.exec())