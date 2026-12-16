from PyQt5.QtCore import Qt, QTimer, QTime, QLocale
from PyQt5.QtGui import QDoubleValidator, QIntValidator, QFont
from PyQt5.QtWidgets import (
       QApplication, QWidget,
       QHBoxLayout, QVBoxLayout, QGridLayout,
       QGroupBox, QRadioButton,
       QPushButton, QLabel, QListWidget, QLineEdit)
from instr import *

class PantallaLongitud(QWidget):
    def __init__(self, volver_calback):
        super().__init__()
        self.setWindowTitle("longitud")
        self.setFixedSize(350,320)
        layout = QVBoxLayout()

        group = QGroupBox("opciones de longitud")
        layout_group = QVBoxLayout() 

        self.rb1 = QRadioButton("Kilometros a Metros")
        self.rb2 = QRadioButton("Metros a Kilometros")
        self.rb3 = QRadioButton("Kilometros a Millas")
        self.rb4 = QRadioButton("Millas a Kilometros")

        self.rb1.setChecked(True)
        layout_group.addWidget(self.rb1)
        layout_group.addWidget(self.rb2)
        layout_group.addWidget(self.rb3)
        layout_group.addWidget(self.rb4)
        group.setLayout(layout_group)
        layout.addWidget(group)

        self.entrada = QLineEdit("Ingresar el valor")
        layout.addWidget(self.entrada)

        btn_calcular = QPushButton("Calcular")
        btn_calcular.clicked.connect(self.calcular)
        layout.addWidget(btn_calcular)

        self.lbl_resultado = QLabel("Resultado: ")
        layout.addWidget(self.lbl_resultado)

        btn_volver = QPushButton("Volver")
        btn_volver.clicked.connect(volver_calback)
        layout.addWidget(btn_volver)

        self.setLayout(layout)

    def calcular(self):
        texto = self.entrada.text()
        if not texto or not texto.isdigit():
            self.lbl_resultado.setText("Error: Ingrese un número valido")
            self.lbl_resultado.setStyleSheet("color: rgb(255,0,0)")
            return

        valor = float(texto)
        if self.rb1.isChecked():
            res = valor * 1000
        elif self.rb2.isChecked():
            res = valor / 1000
        elif self.rb3.isChecked():
            res = valor / 1.6093
        elif self.rb4.isChecked():
            res = valor * 1.6093

        self.lbl_resultado.setText("Resultado: "+ str(res))
        self.lbl_resultado.setStyleSheet("color: rgb(0,0,0)")
        self.lbl_resultado.setFont(QFont("Georgia", 14))