import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QVBoxLayout,
)


class Login(QDialog):
  """Diálogo de inicio de sesión con validación de credenciales."""

  def __init__(self, parent=None):
    super().__init__(parent)

    self.setWindowTitle("Inicio de sesión")
    self.setMinimumWidth(320)

    layout_principal = QVBoxLayout(self)

    # 2. QFormLayout para organizar los campos de usuario y contraseña
    formulario = QFormLayout()

    self.campo_usuario = QLineEdit(self)
    self.campo_usuario.setPlaceholderText("Introduce el usuario")

    self.campo_contrasena = QLineEdit(self)
    self.campo_contrasena.setPlaceholderText("Introduce la contraseña")
    # 3. Modo contraseña oculta
    self.campo_contrasena.setEchoMode(QLineEdit.EchoMode.Password)

    formulario.addRow("Usuario:", self.campo_usuario)
    formulario.addRow("Contraseña:", self.campo_contrasena)
    layout_principal.addLayout(formulario)

    # 4. Botones «Aceptar» y «Cancelar» mediante QDialogButtonBox
    botones = QDialogButtonBox(
        QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
        self,
    )
    boton_ok = botones.button(QDialogButtonBox.StandardButton.Ok)
    boton_cancelar = botones.button(QDialogButtonBox.StandardButton.Cancel)
    if boton_ok is not None:
      boton_ok.setText("Aceptar")
    if boton_cancelar is not None:
      boton_cancelar.setText("Cancelar")

    layout_principal.addWidget(botones)

    # Conectamos «Aceptar» a nuestra validación y «Cancelar» a reject()
    if boton_ok is not None:
      boton_ok.clicked.connect(self.validar_credenciales)
    botones.rejected.connect(self.reject)

  @Slot()
  def validar_credenciales(self):
    usuario = self.campo_usuario.text().strip()
    contrasena = self.campo_contrasena.text()

    # 5. Permite el acceso únicamente con usuario 'admin' y contraseña 'admin'
    if usuario == "admin" and contrasena == "admin":
      self.accept()
    else:
      # 6. Mensaje de advertencia, borra contraseña y mantiene abierto el diálogo
      QMessageBox.warning(
          self,
          "Credenciales incorrectas",
          "El usuario o la contraseña no son válidos. Inténtalo de nuevo.",
      )
      self.campo_contrasena.clear()
      self.campo_contrasena.setFocus()


class VentanaPrincipalDemo(QMainWindow):
  """Ventana principal de la aplicación de demostración."""

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Aplicación de demostración — Sesión iniciada")
    self.resize(800, 500)

    etiqueta = QLabel("Acceso concedido. Bienvenido a la aplicación.", self)
    etiqueta.setAlignment(Qt.AlignCenter)
    self.setCentralWidget(etiqueta)


class GestorAccesoApp:
  """Coordina el diálogo de acceso con open() y señales antes de abrir la ventana."""

  def __init__(self, app):
    self.app = app
    self.ventana_principal = None
    self.dialogo_login = Login()

    # Conexiones mediante señales (en lugar de usar exec())
    self.dialogo_login.accepted.connect(self.al_aceptar_login)
    self.dialogo_login.rejected.connect(self.al_cancelar_login)

  def iniciar(self):
    self.dialogo_login.open()

  @Slot()
  def al_aceptar_login(self):
    # 7. Abre una ventana principal maximizada solo tras un acceso válido
    self.ventana_principal = VentanaPrincipalDemo()
    self.ventana_principal.showMaximized()

  @Slot()
  def al_cancelar_login(self):
    # 8. Si cancela o cierra con la X, termina la aplicación sin mostrar la ventana principal
    self.app.quit()


if __name__ == "__main__":
  aplicacion = QApplication(sys.argv)
  # Evita que el cierre del diálogo antes de mostrar la ventana termine la app por defecto
  aplicacion.setQuitOnLastWindowClosed(False)

  gestor = GestorAccesoApp(aplicacion)
  gestor.iniciar()

  sys.exit(aplicacion.exec())