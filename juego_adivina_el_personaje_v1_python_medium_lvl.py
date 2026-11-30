from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (
    QWidget, QApplication, QPushButton,
    QHBoxLayout, QVBoxLayout, QLabel,
    QRadioButton, QButtonGroup
)

app = QApplication([])

window = QWidget()
window.setWindowTitle("Descubre al personaje!")
window.resize(550, 300)

# Layout principal
main_layout = QVBoxLayout()

# Grupo de botones
button_group = QButtonGroup()

# Layout para las imágenes y opciones
options_layout = QHBoxLayout()

# Datos de los personajes
characters = [
    ("pac-1.png", 1),
    ("kitty.png", 2),
    ("dinosaur.png", 3),
    ("Arrowman.png", 4)
]

# Crear imágenes y botones
for picture, number in characters:

    option_layout = QVBoxLayout()

    # Imagen
    image_label = QLabel()
    pixmap = QPixmap(picture)

    image_label.setPixmap(
        pixmap.scaled(
            90, 90,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
    )

    image_label.setAlignment(Qt.AlignCenter)

    # RadioButton
    radio_button = QRadioButton(str(number))
    radio_button.setChecked(number == 1)

    button_group.addButton(radio_button, number)

    # Agregar imagen y botón a su columna
    option_layout.addWidget(image_label)
    option_layout.addWidget(
        radio_button,
        alignment=Qt.AlignCenter
    )

    options_layout.addLayout(option_layout)


# Texto de resultados
title = QLabel("¿Quién es el personaje?")
title.setAlignment(Qt.AlignCenter)

# Botón para comprobar
button = QPushButton("Marcar")

def radio_button_check():

    respuesta = button_group.checkedId()

    title.setText("Tu opción es: " + str(respuesta))

    if respuesta == 1:
        mensaje = "¡Correcta!"
    else:
        mensaje = "¡Incorrecta!"

    QTimer.singleShot(
        1500,
        lambda: title.setText(mensaje)
    )


button.clicked.connect(radio_button_check)

# Organizar ventana
main_layout.addLayout(options_layout)
main_layout.addWidget(title)
main_layout.addWidget(button)

window.setLayout(main_layout)
window.show()

app.exec_()