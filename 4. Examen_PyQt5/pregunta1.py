from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QGroupBox,
    QRadioButton, QPushButton, QLabel
)

from instr import *
from pregunta2 import Pregunta2


class Pregunta1(QWidget):
    def __init__(self, volver_calback):
        super().__init__()

        self.volver_calback = volver_calback

        self.setWindowTitle("1 / 5")
        self.setFixedSize(350, 320)

        layout = QVBoxLayout()
        self.puntuaje = 0

        group = QGroupBox(txt_pregunta1)
        layout_group = QVBoxLayout()

        self.rb1 = QRadioButton(txt_respuesta1pregunta1)
        self.rb2 = QRadioButton(txt_respuesta2pregunta1)
        self.rb3 = QRadioButton(txt_respuesta3pregunta1)
        self.rb4 = QRadioButton(txt_respuesta4pregunta1)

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
        if self.rb3.isChecked():
            self.puntuaje += 1

        self.ir_pregunta2()

    def ir_pregunta2(self):
        self.ventana = Pregunta2(
            self.puntuaje,
            self.volver_calback
        )
        self.ventana.show()
        self.close()

    def volver(self):
        self.close()
        self.volver_calback()