from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton
)


class Resultados(QWidget):
    def __init__(self, puntuacion, volver_calback):
        super().__init__()

        self.volver_calback = volver_calback

        self.setWindowTitle("Resultados")
        self.setFixedSize(350, 250)

        layout = QVBoxLayout()

        titulo = QLabel("Resultados del examen")
        layout.addWidget(titulo)

        lbl_puntuacion = QLabel("Puntuación: " + str(puntuacion) + " / 5")
        layout.addWidget(lbl_puntuacion)

        porcentaje = puntuacion * 20
        lbl_porcentaje = QLabel("Calificación: " + str(porcentaje) + "%")
        layout.addWidget(lbl_porcentaje)

        if puntuacion == 5:
            mensaje = "¡Excelente trabajo!"
        elif puntuacion >= 3:
            mensaje = "¡Buen trabajo!"
        else:
            mensaje = "Sigue practicando."

        lbl_mensaje = QLabel(mensaje)
        layout.addWidget(lbl_mensaje)

        btn_volver = QPushButton("Volver al menú")
        btn_volver.clicked.connect(self.volver)
        layout.addWidget(btn_volver)

        self.setLayout(layout)

    def volver(self):
        self.close()
        self.volver_calback()