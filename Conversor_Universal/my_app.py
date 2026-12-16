from PyQt5.QtCore import Qt, QTimer, QTime, QLocale
from PyQt5.QtGui import QDoubleValidator, QIntValidator, QFont
from PyQt5.QtWidgets import (
       QApplication, QWidget,
       QHBoxLayout, QVBoxLayout, QGridLayout,
       QGroupBox, QRadioButton,
       QPushButton, QLabel, QListWidget, QLineEdit)
from instr import *
from longitud import *
from peso import *
from tiempo import *
from temperatura import *

class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(txt_title)
        self.setFixedSize(500,300)
        layout = QVBoxLayout()
        title = QLabel("=== " + txt_title + " ===")
        title.setFont(QFont("Times", 16, QFont.Bold))
        layout.addWidget(title, alignment= Qt.AlignCenter)

        btn_tem = QPushButton("1. Temperatura")
        btn_long = QPushButton("2. Longitud")
        btn_tiem = QPushButton("3. Tiempo")
        btn_peso = QPushButton("4. Peso")

        btn_tem.clicked.connect(self.ir_temperatura)
        btn_long.clicked.connect(self.ir_longitud)
        btn_tiem.clicked.connect(self.ir_tiempo)
        btn_peso.clicked.connect(self.ir_peso)


        layout.addWidget(btn_tem)
        layout.addWidget(btn_long)
        layout.addWidget(btn_tiem)
        layout.addWidget(btn_peso)

        self.setLayout(layout)

    def ir_temperatura(self):
        self.abrir_pantalla(PantallaTemperatura)

    def ir_longitud(self):
        self.abrir_pantalla(PantallaLongitud)

    def ir_tiempo(self):
        self.abrir_pantalla(PantallaTiempo)
    
    def ir_peso(self):
        self.abrir_pantalla(PantallaPeso)
        
    def abrir_pantalla(self, clase_pantalla):
        self.hide()
        self.ventana_secundaria = clase_pantalla(self.volver_menu)
        self.ventana_secundaria.show()
        
    def volver_menu(self):
        self.ventana_secundaria.close()
        self.show()

def main():
    app = QApplication([])
    ventana = VentanaPrincipal()
    ventana.show()
    app.exec_()
        
main()