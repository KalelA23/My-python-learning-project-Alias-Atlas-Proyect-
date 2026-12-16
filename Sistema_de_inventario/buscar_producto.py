from PyQt5.QtWidgets import (
    QWidget, QLabel,
    QVBoxLayout,
    QPushButton, QLineEdit,
    QMessageBox
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class BuscarProducto(QWidget):

    def __init__(self, volver_calback, tabla):
        super().__init__()

        self.volver_calback = volver_calback
        self.tabla = tabla

        self.setWindowTitle("Buscar producto")
        self.setGeometry(200, 200, 450, 300)

        self.titulo = QLabel("BUSCAR PRODUCTO")
        self.titulo.setFont(QFont("Times", 18, QFont.Bold))

        self.lbl_nombre = QLabel("Nombre del producto:")
        self.txt_nombre = QLineEdit()

        self.btn_buscar = QPushButton("BUSCAR PRODUCTO")
        self.btn_buscar.clicked.connect(self.buscar)

        self.btn_volver = QPushButton("VOLVER AL INVENTARIO")
        self.btn_volver.clicked.connect(self.volver)

        layout = QVBoxLayout()

        layout.addWidget(self.titulo, alignment=Qt.AlignCenter)
        layout.addWidget(self.lbl_nombre)
        layout.addWidget(self.txt_nombre)
        layout.addWidget(self.btn_buscar)
        layout.addWidget(self.btn_volver)

        self.setLayout(layout)

    def buscar(self):

        nombre = self.txt_nombre.text().strip()

        if not nombre:
            QMessageBox.warning(
                self, "Advertencia",
                "Ingresa el nombre del producto."
            )
            return

        for fila in range(self.tabla.rowCount()):

            item = self.tabla.item(fila, 0)

            if item and item.text().lower() == nombre.lower():

                precio = self.tabla.item(fila, 1).text()
                cantidad = self.tabla.item(fila, 2).text()

                QMessageBox.information(
                    self,
                    "Producto encontrado",
                    f"Producto: {item.text()}\n"
                    f"Precio: {precio}\n"
                    f"Cantidad: {cantidad}"
                )
                return

        QMessageBox.warning(
            self,
            "No encontrado",
            "El producto no existe en el inventario."
        )

    def volver(self):
        self.volver_calback()
        self.close()