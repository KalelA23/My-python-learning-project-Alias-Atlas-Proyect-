from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QGroupBox,
    QRadioButton, QPushButton, QLabel
)

from instr import *
from pregunta4 import Pregunta4


class Pregunta3(QWidget):
    def __init__(self, puntuacion, volver_calback):
        super().__init__()

        self.volver_calback = volver_calback
        self.puntuaje = puntuacion

        self.setWindowTitle("3 / 5")
        self.setFixedSize(350, 320)

        layout = QVBoxLayout()

        group = QGroupBox(txt_pregunta3)
        layout_group = QVBoxLayout()

        self.rb1 = QRadioButton(txt_respuesta1pregunta3)
        self.rb2 = QRadioButton(txt_respuesta2pregunta3)
        self.rb3 = QRadioButton(txt_respuesta3pregunta3)
        self.rb4 = QRadioButton(txt_respuesta4pregunta3)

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

        self.ir_pregunta4()

    def ir_pregunta4(self):
        self.ventana = Pregunta4(
            self.puntuaje,
            self.volver_calback
        )
        self.ventana.show()
        self.close()

    def volver(self):
        self.close()
        self.volver_calback()