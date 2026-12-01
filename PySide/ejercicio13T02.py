import sys
from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QStackedLayout,
    QVBoxLayout,
    QWidget,
)


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestor de Proyectos - Interfaz Organizada")
        self.resize(800, 500)
        self.setMinimumSize(600, 400)

        # 2. Utiliza un QWidget como contenedor central
        contenedor_central = QWidget()
        self.setCentralWidget(contenedor_central)

        # 3. Emplea un QHBoxLayout principal para dividir la ventana en dos zonas
        layout_principal = QHBoxLayout(contenedor_central)


        widget_navegacion = QWidget()
        widget_navegacion.setStyleSheet("background-color: #f0f0f0;") # Estilo suave para diferenciar zona
        layout_navegacion = QVBoxLayout(widget_navegacion)

        # 4. Colocar tres botones de navegación
        btn_proyectos = QPushButton("Proyectos")
        btn_usuarios = QPushButton("Usuarios")
        btn_configuracion = QPushButton("Configuración")

        layout_navegacion.addWidget(btn_proyectos)
        layout_navegacion.addWidget(btn_usuarios)
        layout_navegacion.addWidget(btn_configuracion)

        layout_navegacion.addStretch()


        self.panel_contenido = QStackedLayout()

        pagina_proyectos = QWidget()
        layout_pagina_proyectos = QVBoxLayout(pagina_proyectos)

        # 5. Incorporar un formulario
        formulario_proyecto = QFormLayout()
        txt_nombre = QLineEdit()
        txt_nombre.setPlaceholderText("Introduce el nombre del proyecto")
        txt_responsable = QLineEdit()
        txt_responsable.setPlaceholderText("Nombre del responsable")
        
        formulario_proyecto.addRow("Nombre del proyecto:", txt_nombre)
        formulario_proyecto.addRow("Responsable:", txt_responsable)

        # 6. Añadir debajo del formulario una fila con botones de acción
        layout_botones_accion = QHBoxLayout()
        btn_cancelar = QPushButton("Cancelar")
        btn_guardar = QPushButton("Guardar")
        
        # 7. Utiliza addStretch() para mantener los botones agrupados a la derecha
        layout_botones_accion.addStretch() 
        layout_botones_accion.addWidget(btn_cancelar)
        layout_botones_accion.addWidget(btn_guardar)

        layout_pagina_proyectos.addLayout(formulario_proyecto)
        layout_pagina_proyectos.addLayout(layout_botones_accion)
        layout_pagina_proyectos.addStretch()

        pagina_usuarios = QWidget()
        layout_usu = QVBoxLayout(pagina_usuarios)
        layout_usu.addWidget(QLabel("<h2>Gestión de Usuarios</h2><p>Aquí iría la tabla de usuarios.</p>"))
        layout_usu.addStretch()

        self.panel_contenido.addWidget(pagina_proyectos) # Índice 0
        self.panel_contenido.addWidget(pagina_usuarios)  # Índice 1

        contenedor_derecho = QWidget()
        contenedor_derecho.setLayout(self.panel_contenido)

        layout_principal.addWidget(widget_navegacion, stretch=1) # Proporción de tamaño
        layout_principal.addWidget(contenedor_derecho, stretch=3) # Más espacio para el contenido

        btn_proyectos.clicked.connect(lambda: self.panel_contenido.setCurrentIndex(0))
        btn_usuarios.clicked.connect(lambda: self.panel_contenido.setCurrentIndex(1))
        btn_configuracion.clicked.connect(lambda: self.panel_contenido.setCurrentIndex(1))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())