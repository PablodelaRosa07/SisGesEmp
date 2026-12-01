import getpass
import platform
import sys
from PySide6.QtCore import Qt, QTimer, Slot
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QStyle,
    QToolBar,
)


class VentanaBarraEstado(QMainWindow):

  def __init__(self):
    super().__init__()

    self.setWindowTitle("Barra de Estado - Información sin Duplicados")
    self.resize(680, 380)
    self.setMinimumSize(500, 260)

    self.etiqueta_central = QLabel(
        "Usa el menú o la barra de herramientas para probar los mensajes y los"
        " indicadores de estado.",
        self,
    )
    self.etiqueta_central.setAlignment(Qt.AlignCenter)
    self.setCentralWidget(self.etiqueta_central)

    # 4. Indicador permanente con el nombre del usuario (creado una sola vez)
    usuario = getpass.getuser()
    self.label_usuario = QLabel(f"Usuario: {usuario}", self)
    self.statusBar().addPermanentWidget(self.label_usuario)

    # Indicador permanente para el sistema operativo (creado una sola vez para no duplicar)
    self.label_so = QLabel("SO: sin consultar", self)
    self.statusBar().addPermanentWidget(self.label_so)

    # Temporizador opcional para alternar entre dos mensajes
    self.temporizador = QTimer(self)
    self.temporizador.setInterval(2000)  # Cada 2 segundos
    self.alternar_estado = False
    self.temporizador.timeout.connect(self.alternar_mensaje_timer)

    # Iconos estándar de Qt
    icono_mensaje = self.style().standardIcon(QStyle.SP_MessageBoxInformation)
    icono_limpiar = self.style().standardIcon(QStyle.SP_DialogResetButton)
    icono_so = self.style().standardIcon(QStyle.SP_ComputerIcon)
    icono_timer_iniciar = self.style().standardIcon(QStyle.SP_MediaPlay)
    icono_timer_parar = self.style().standardIcon(QStyle.SP_MediaStop)

    # 1. Acción para mostrar un mensaje temporal durante 3 segundos (3000 ms)
    self.accion_mensaje_temporal = QAction(
        icono_mensaje, "Mensaje temporal (3s)", self
    )
    self.accion_mensaje_temporal.triggered.connect(self.mostrar_mensaje_3s)

    # 2. Acción para eliminar el mensaje temporal
    self.accion_limpiar_mensaje = QAction(
        icono_limpiar, "Eliminar mensaje", self
    )
    self.accion_limpiar_mensaje.triggered.connect(self.eliminar_mensaje)

    # 3. Acción que muestra/actualiza el nombre del sistema operativo
    self.accion_mostrar_so = QAction(icono_so, "Mostrar SO", self)
    self.accion_mostrar_so.triggered.connect(self.mostrar_sistema_operativo)

    # Ampliación: acciones para iniciar y detener el QTimer
    self.accion_iniciar_timer = QAction(
        icono_timer_iniciar, "Alternar mensajes", self
    )
    self.accion_iniciar_timer.triggered.connect(self.iniciar_temporizador)

    self.accion_detener_timer = QAction(
        icono_timer_parar, "Detener temporizador", self
    )
    self.accion_detener_timer.triggered.connect(self.detener_temporizador)

    # Añadir acciones al menú
    menu_estado = self.menuBar().addMenu("&Estado")
    menu_estado.addAction(self.accion_mensaje_temporal)
    menu_estado.addAction(self.accion_limpiar_mensaje)
    menu_estado.addSeparator()
    menu_estado.addAction(self.accion_mostrar_so)
    menu_estado.addSeparator()
    menu_estado.addAction(self.accion_iniciar_timer)
    menu_estado.addAction(self.accion_detener_timer)

    # Añadir acciones a la barra de herramientas
    barra_herramientas = QToolBar("Barra de estado", self)
    barra_herramientas.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
    barra_herramientas.addAction(self.accion_mensaje_temporal)
    barra_herramientas.addAction(self.accion_limpiar_mensaje)
    barra_herramientas.addSeparator()
    barra_herramientas.addAction(self.accion_mostrar_so)
    barra_herramientas.addSeparator()
    barra_herramientas.addAction(self.accion_iniciar_timer)
    barra_herramientas.addAction(self.accion_detener_timer)
    self.addToolBar(barra_herramientas)

  @Slot()
  def mostrar_mensaje_3s(self):
    # showMessage(texto, timeout_en_ms) muestra un mensaje temporal en la zona normal
    self.statusBar().showMessage(
        "Aviso temporal: operación iniciada correctamente.", 3000
    )

  @Slot()
  def eliminar_mensaje(self):
    self.statusBar().clearMessage()

  @Slot()
  def mostrar_sistema_operativo(self):
    # 5. Actualizamos el QLabel existente sin crear uno nuevo
    nombre_so = platform.system()
    version_so = platform.release()
    self.label_so.setText(f"SO: {nombre_so} ({version_so})")
    self.statusBar().showMessage(
        f"Sistema operativo detectado: {nombre_so} {version_so}", 3000
    )

  @Slot()
  def iniciar_temporizador(self):
    if not self.temporizador.isActive():
      self.alternar_estado = False
      self.alternar_mensaje_timer()
      self.temporizador.start()

  @Slot()
  def detener_temporizador(self):
    if self.temporizador.isActive():
      self.temporizador.stop()
      self.statusBar().clearMessage()

  @Slot()
  def alternar_mensaje_timer(self):
    if not self.alternar_estado:
      self.statusBar().showMessage(
          "Estado periódico A: sincronizando datos...", 0
      )
      self.alternar_estado = True
    else:
      self.statusBar().showMessage("Estado periódico B: todo en orden.", 0)
      self.alternar_estado = False


if __name__ == "__main__":
  app = QApplication(sys.argv)
  ventana = VentanaBarraEstado()
  ventana.show()
  sys.exit(app.exec())