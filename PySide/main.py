import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QScrollArea
)
from tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

# Ventana principal con tamaño inicial 420 x 450
ventana = QWidget()
ventana.setWindowTitle("Mis tareas (UD3)")
ventana.resize(420, 450)

layout_ventana = QVBoxLayout(ventana)
layout_ventana.setContentsMargins(10, 10, 10, 10)

# Contenedor interno que albergará todas las tarjetas
contenedor_tarjetas = QWidget()
layout_tarjetas = QVBoxLayout(contenedor_tarjetas)
layout_tarjetas.setSpacing(12)

# Crear 8 tarjetas con distintos datos
tarea1 = TarjetaTarea(
    "Preparar presentación",
    "Crear las diapositivas iniciales del proyecto.",
    "Pendiente"
)
tarea2 = TarjetaTarea(
    "Revisar documentación",
    "Comprobar los documentos antes de la entrega.",
    "Pendiente"
)
tarea3 = TarjetaTarea(
    "Preparar examen",
    "Resolver los ejercicios de repaso de la unidad.",
    "En progreso"
)
tarea4 = TarjetaTarea(
    "Diseñar base de datos",
    "Definir tablas, claves primarias y relaciones.",
    "Completada"
)
tarea5 = TarjetaTarea(
    "Configurar repositorio Git",
    "Crear ramas de trabajo y subir el proyecto base.",
    "Completada"
)
tarea6 = TarjetaTarea(
    "Probar componentes PySide6",
    "Verificar layouts, márgenes y estilos QSS en distintas resoluciones.",
    "En progreso"
)
tarea7 = TarjetaTarea(
    "Redactar memoria técnica",
    "Documentar decisiones de diseño y arquitectura.",
    "Pendiente"
)
tarea8 = TarjetaTarea(
    "Ensayar exposición final",
    "Practicar la demostración de la aplicación en directo.",
    "Pendiente"
)

# Modificar mediante métodos públicos:
# - Título de una tarjeta
tarea1.set_titulo("Presentación de la UD3")
# - Estado de otra tarjeta
tarea2.set_estado("Completada")
# - Texto del botón de una tercera tarjeta
tarea3.set_texto_boton("Revisar tarea")

tarjetas = [
    tarea1, tarea2, tarea3, tarea4,
    tarea5, tarea6, tarea7, tarea8
]

for tarjeta in tarjetas:
    layout_tarjetas.addWidget(tarjeta)

# Configurar área de desplazamiento vertical
scroll_area = QScrollArea()
scroll_area.setWidget(contenedor_tarjetas)
scroll_area.setWidgetResizable(True)

layout_ventana.addWidget(scroll_area)

ventana.show()
sys.exit(app.exec())