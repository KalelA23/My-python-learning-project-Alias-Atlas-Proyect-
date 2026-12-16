from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QVBoxLayout, QPushButton, QLabel
)

from instr import txt_title
from inventario_principal import Inventario

class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(txt_title)
        self.setFixedSize(500, 300)

        layout = QVBoxLayout()

        title = QLabel("=== " + txt_title + " ===")
        title.setFont(QFont("Times", 16, QFont.Bold))

        layout.addWidget(title, alignment=Qt.AlignCenter)

        btn_inicio = QPushButton("1. Iniciar")
        btn_salir = QPushButton("2. Salir")

        btn_inicio.clicked.connect(self.ir_inicio)
        btn_salir.clicked.connect(self.close)

        layout.addWidget(btn_inicio)
        layout.addWidget(btn_salir)

        self.setLayout(layout)

    def ir_inicio(self):
        self.hide()

        self.ventana_secundaria = Inventario(self.volver_menu)
        self.ventana_secundaria.show()

    def volver_menu(self):
        self.show()


def main():
    app = QApplication([])
    ventana = VentanaPrincipal()
    ventana.show()
    app.exec_()


main()