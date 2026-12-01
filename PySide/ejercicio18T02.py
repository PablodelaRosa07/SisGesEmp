import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class DialogoModoFuncionamiento(QDialog):
  """Diálogo modal personalizado para seleccionar entre Modo A y Modo B."""

  def __init__(self, modo_actual, parent=None):
    super().__init__(parent)

    self.setWindowTitle("Seleccionar modo de funcionamiento")
    self.setMinimumWidth(340)

    layout = QVBoxLayout(self)

    etiqueta_instruccion = QLabel("Elige el modo de funcionamiento:", self)
    layout.addWidget(etiqueta_instruccion)

    # 2. QComboBox con «Modo A» y «Modo B»
    self.combo_modo = QComboBox(self)
    self.combo_modo.addItem("Modo A", "A")
    self.combo_modo.addItem("Modo B", "B")

    # Preseleccionar el modo que está activo actualmente
    indice_actual = self.combo_modo.findData(modo_actual)
    if indice_actual >= 0:
      self.combo_modo.setCurrentIndex(indice_actual)

    layout.addWidget(self.combo_modo)

    # Etiqueta oculta/vacía para mostrar la ayuda sin cerrar el diálogo
    self.etiqueta_ayuda = QLabel("", self)
    self.etiqueta_ayuda.setWordWrap(True)
    layout.addWidget(self.etiqueta_ayuda)

    # 3. Botones «Aceptar», «Cancelar» y «Ayuda»
    botones = QDialogButtonBox(self)
    boton_aceptar = botones.addButton("Aceptar", QDialogButtonBox.AcceptRole)
    boton_cancelar = botones.addButton(
        "Cancelar", QDialogButtonBox.RejectRole
    )
    boton_ayuda = botones.addButton("Ayuda", QDialogButtonBox.HelpRole)

    # Evitar que el botón Ayuda actúe como botón por defecto de Aceptar
    boton_aceptar.setAutoDefault(False)
    boton_cancelar.setAutoDefault(False)
    boton_ayuda.setAutoDefault(False)

    layout.addWidget(botones)

    # Conectar Aceptar y Cancelar a las ranuras estándar de QDialog
    boton_aceptar.clicked.connect(self.accept)
    boton_cancelar.clicked.connect(self.reject)

    # 6. El botón «Ayuda» muestra una explicación sin cerrar el diálogo
    boton_ayuda.clicked.connect(self.mostrar_ayuda)

  @Slot()
  def mostrar_ayuda(self):
    self.etiqueta_ayuda.setText(
        "Ayuda: el Modo A prioriza la velocidad de respuesta y el Modo B"
        " aplica comprobaciones adicionales. Pulsa Aceptar para confirmar o"
        " Cancelar para mantener el modo actual."
    )

  def modo_seleccionado(self):
    return self.combo_modo.currentData()


class VentanaPrincipalModos(QMainWindow):

  def __init__(self):
    super().__init__()

    # Modo inicial por defecto
    self.modo_activo = "A"
    self.actualizar_titulo_modo()
    self.resize(450, 220)
    self.setMinimumSize(320, 180)

    # 1. Ventana principal con el botón «Elegir modo»
    contenedor = QWidget(self)
    layout = QVBoxLayout(contenedor)

    self.etiqueta_estado = QLabel(
        f"Configuración actual: Modo {self.modo_activo}", self
    )
    self.etiqueta_estado.setAlignment(Qt.AlignCenter)

    self.boton_elegir_modo = QPushButton("Elegir modo", self)
    self.boton_elegir_modo.clicked.connect(self.abrir_dialogo_modo)

    layout.addWidget(self.etiqueta_estado)
    layout.addWidget(self.boton_elegir_modo)
    self.setCentralWidget(contenedor)

    self.dialogo = None

  def actualizar_titulo_modo(self):
    # 4. Al aceptar, el título mostrará «Modo A activado» o «Modo B activado»
    self.setWindowTitle(f"Modo {self.modo_activo} activado")

  @Slot()
  def abrir_dialogo_modo(self):
    # 7. Utilizar preferentemente open() y señales para gestionar el resultado
    self.dialogo = DialogoModoFuncionamiento(self.modo_activo, self)
    self.dialogo.accepted.connect(self.al_aceptar_dialogo)
    self.dialogo.rejected.connect(self.al_cancelar_dialogo)
    self.dialogo.open()

  @Slot()
  def al_aceptar_dialogo(self):
    if self.dialogo is not None:
      self.modo_activo = self.dialogo.modo_seleccionado()
      self.actualizar_titulo_modo()
      self.etiqueta_estado.setText(
          f"Configuración actual: Modo {self.modo_activo}"
      )
      print(f"[CONSOLA] Cambio confirmado: Modo {self.modo_activo} activado.")

  @Slot()
  def al_cancelar_dialogo(self):
    # 5. Al cancelar (o cerrar con la X), se conserva el modo anterior
    print(
        "[CONSOLA] Selección cancelada. Se mantiene el Modo"
        f" {self.modo_activo}."
    )


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaPrincipalModos()
  ventana.show()
  sys.exit(app.exec())