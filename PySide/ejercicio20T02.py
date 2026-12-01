from pathlib import Path
import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import (
    QApplication,
    QColorDialog,
    QFileDialog,
    QFontDialog,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class EditorConPreferencias(QMainWindow):

  def __init__(self):
    super().__init__()

    self.ruta_actual = None
    self.modificado = False

    self.resize(800, 520)
    self.setMinimumSize(550, 350)

    contenedor = QWidget(self)
    layout_principal = QVBoxLayout(contenedor)

    # Fila superior con los botones de acción
    layout_botones = QHBoxLayout()
    self.btn_abrir = QPushButton("Abrir archivo", self)
    self.btn_guardar = QPushButton("Guardar archivo", self)
    self.btn_color_fondo = QPushButton("Color de fondo", self)
    self.btn_fuente = QPushButton("Fuente", self)

    layout_botones.addWidget(self.btn_abrir)
    layout_botones.addWidget(self.btn_guardar)
    layout_botones.addWidget(self.btn_color_fondo)
    layout_botones.addWidget(self.btn_fuente)
    layout_botones.addStretch()

    layout_principal.addLayout(layout_botones)

    # Editor de texto principal
    self.editor = QTextEdit(self)
    self.editor.setPlaceholderText("Escribe aquí o abre un archivo de texto...")
    layout_principal.addWidget(self.editor)

    self.setCentralWidget(contenedor)

    # Colores iniciales con contraste claro y legible
    self.color_fondo = QColor("#FFFFFF")
    self.color_texto = QColor("#1E1E1E")
    self.aplicar_colores_editor()

    # Barra de estado inicial
    self.statusBar().showMessage("Editor listo")
    self.actualizar_titulo()

    # Conexiones de señales
    self.btn_abrir.clicked.connect(self.abrir_archivo)
    self.btn_guardar.clicked.connect(self.guardar_archivo)
    self.btn_color_fondo.clicked.connect(self.cambiar_color_fondo)
    self.btn_fuente.clicked.connect(self.cambiar_fuente)
    self.editor.textChanged.connect(self.marcar_modificado)

  def actualizar_titulo(self):
    """Muestra el nombre del archivo abierto y un asterisco si hay cambios pendientes."""
    nombre_archivo = (
        self.ruta_actual.name if self.ruta_actual is not None else "Sin título"
    )
    marca_cambios = "*" if self.modificado else ""
    self.setWindowTitle(
        f"{marca_cambios}{nombre_archivo} — Editor con Preferencias"
    )

  def aplicar_colores_editor(self):
    """Aplica el color de fondo y ajusta el color del texto para mantener contraste."""
    # Luminancia relativa aproximada para decidir entre texto oscuro o claro
    luminancia = (
        0.299 * self.color_fondo.red()
        + 0.587 * self.color_fondo.green()
        + 0.114 * self.color_fondo.blue()
    )
    if luminancia < 128:
      self.color_texto = QColor("#F5F5F5")
    else:
      self.color_texto = QColor("#1E1E1E")

    estilo = (
        f"QTextEdit {{ background-color: {self.color_fondo.name()};"
        f" color: {self.color_texto.name()}; }}"
    )
    self.editor.setStyleSheet(estilo)

  @Slot()
  def marcar_modificado(self):
    if not self.modificado:
      self.modificado = True
      self.actualizar_titulo()

  @Slot()
  def abrir_archivo(self):
    ruta_str, _ = QFileDialog.getOpenFileName(
        self,
        "Abrir archivo de texto",
        "",
        "Archivos de texto (*.txt);;Todos los archivos (*)",
    )
    if not ruta_str:
      self.statusBar().showMessage("Apertura cancelada", 2500)
      return

    ruta = Path(ruta_str)
    # Leer contenido de forma segura (UTF-8 con fallback por si el .txt viene en latin-1)
    try:
      contenido = ruta.read_text(encoding="utf-8")
    except UnicodeDecodeError:
      contenido = ruta.read_text(encoding="latin-1")

    self.editor.blockSignals(True)
    self.editor.setPlainText(contenido)
    self.editor.blockSignals(False)

    self.ruta_actual = ruta
    self.modificado = False
    self.actualizar_titulo()
    self.statusBar().showMessage(f"Archivo abierto: {ruta.name}", 3000)

  @Slot()
  def guardar_archivo(self):
    ruta_inicial = str(self.ruta_actual) if self.ruta_actual else ""
    ruta_str, _ = QFileDialog.getSaveFileName(
        self,
        "Guardar archivo de texto",
        ruta_inicial,
        "Archivos de texto (*.txt);;Todos los archivos (*)",
    )
    if not ruta_str:
      self.statusBar().showMessage("Guardado cancelado", 2500)
      return

    ruta = Path(ruta_str)
    if ruta.suffix == "":
      ruta = ruta.with_suffix(".txt")

    contenido = self.editor.toPlainText()
    ruta.write_text(contenido, encoding="utf-8")

    self.ruta_actual = ruta
    self.modificado = False
    self.actualizar_titulo()
    self.statusBar().showMessage(
        f"Archivo guardado correctamente en UTF-8: {ruta.name}", 4000
    )

  @Slot()
  def cambiar_color_fondo(self):
    color_elegido = QColorDialog.getColor(
        self.color_fondo, self, "Seleccionar color de fondo"
    )
    if not color_elegido.isValid():
      self.statusBar().showMessage("Cambio de color cancelado", 2500)
      return

    self.color_fondo = color_elegido
    self.aplicar_colores_editor()
    self.statusBar().showMessage(
        f"Color de fondo actualizado: {self.color_fondo.name()}", 3000
    )

  @Slot()
  def cambiar_fuente(self):
    fuente_actual = self.editor.font()
    aceptado, fuente_elegida = QFontDialog.getFont(
        fuente_actual, self, "Seleccionar fuente"
    )
    if not aceptado or not isinstance(fuente_elegida, QFont):
      self.statusBar().showMessage("Cambio de fuente cancelado", 2500)
      return

    self.editor.setFont(fuente_elegida)
    self.statusBar().showMessage(
        f"Fuente aplicada: {fuente_elegida.family()},"
        f" {fuente_elegida.pointSize()} pt",
        3000,
    )


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = EditorConPreferencias()
  ventana.show()
  sys.exit(app.exec())