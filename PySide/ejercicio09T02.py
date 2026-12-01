import sys
from PySide6.QtCore import QDate, Slot
from PySide6.QtWidgets import QApplication, QDateEdit, QMainWindow


class VentanaFechaEntrega(QMainWindow):

  def __init__(self):
    super().__init__()

    self.date_edit = QDateEdit(self)

    fecha_actual = QDate.currentDate()
    self.date_edit.setDate(fecha_actual)

    self.date_edit.setCalendarPopup(True)

    self.date_edit.setDisplayFormat("dd/MM/yyyy")

    self.setCentralWidget(self.date_edit)

    self.actualizar_titulo(fecha_actual)

    self.date_edit.dateChanged.connect(self.actualizar_titulo)

  @Slot(QDate)
  def actualizar_titulo(self, fecha):
    """Actualiza el título de la ventana con la fecha seleccionada formateada."""
    fecha_formateada = fecha.toString("dd/MM/yyyy")
    self.setWindowTitle(f"Fecha de entrega: {fecha_formateada}")
    print(f"[CONSOLA] Fecha de entrega actualizada: {fecha_formateada}")


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaFechaEntrega()
  ventana.show()
  sys.exit(app.exec())