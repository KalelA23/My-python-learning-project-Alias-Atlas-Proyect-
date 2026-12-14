from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QGroupBox,
    QRadioButton, QPushButton, QLabel
)

from instr import *
from pregunta3 import Pregunta3


class Pregunta2(QWidget):
    def __init__(self, puntuacion, volver_calback):
        super().__init__()

        self.volver_calback = volver_calback
        self.puntuaje = puntuacion

        self.setWindowTitle("2 / 5")
        self.setFixedSize(350, 320)

        layout = QVBoxLayout()

        group = QGroupBox(txt_pregunta2)
        layout_group = QVBoxLayout()

        self.rb1 = QRadioButton(txt_respuesta1pregunta2)
        self.rb2 = QRadioButton(txt_respuesta2pregunta2)
        self.rb3 = QRadioButton(txt_respuesta3pregunta2)
        self.rb4 = QRadioButton(txt_respuesta4pregunta2)

        self.rb1.setChecked(True)

        layout_group.addWidget(self.rb1)
        layout_group.addWidget(self.rb2)
        layout_group.addWidget(self.rb3)
        layout_group.addWidget(self.rb4)

        group.setLayout(layout_group)
        layout.addWidget(group)

        btn_responder = QPushButton("Responder")
        btn_responder.clicked.connect(self.calcular)
        layout.addWidget(btn_responder)

        self.lbl_resultado = QLabel("")
        layout.addWidget(self.lbl_resultado)

        btn_volver = QPushButton("Volver")
        btn_volver.clicked.connect(self.volver)
        layout.addWidget(btn_volver)

        self.setLayout(layout)

    def calcular(self):
        if self.rb1.isChecked() or self.rb4.isChecked():
            self.puntuaje += 1

        self.ir_pregunta3()

    def ir_pregunta3(self):
        self.ventana = Pregunta3(
            self.puntuaje,
            self.volver_calback
        )
        self.ventana.show()
        self.close()

    def volver(self):
        self.close()
        self.volver_calback()