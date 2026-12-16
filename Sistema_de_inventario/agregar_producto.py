from PyQt5.QtWidgets import (
    QWidget, QLabel,
    QVBoxLayout,
    QPushButton, QLineEdit,
    QMessageBox
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class AgregarProducto(QWidget):

    def __init__(self, volver_calback, guardar_calback):
        super().__init__()

        self.volver_calback = volver_calback
        self.guardar_calback = guardar_calback

        self.setWindowTitle("Agregar producto")
        self.setGeometry(200, 200, 450, 400)

        self.titulo = QLabel("AGREGAR PRODUCTO")
        self.titulo.setFont(QFont("Times", 18, QFont.Bold))

        self.lbl_nombre = QLabel("Nombre del producto:")
        self.txt_nombre = QLineEdit()

        self.lbl_precio = QLabel("Precio:")
        self.txt_precio = QLineEdit()

        self.lbl_cantidad = QLabel("Cantidad:")
        self.txt_cantidad = QLineEdit()

        self.btn_agregar = QPushButton("AGREGAR PRODUCTO")
        self.btn_agregar.clicked.connect(self.agregar)

        self.btn_volver = QPushButton("VOLVER AL INVENTARIO")
        self.btn_volver.clicked.connect(self.volver)

        layout = QVBoxLayout()

        layout.addWidget(self.titulo, alignment=Qt.AlignCenter)

        layout.addWidget(self.lbl_nombre)
        layout.addWidget(self.txt_nombre)

        layout.addWidget(self.lbl_precio)
        layout.addWidget(self.txt_precio)

        layout.addWidget(self.lbl_cantidad)
        layout.addWidget(self.txt_cantidad)

        layout.addWidget(self.btn_agregar)
        layout.addWidget(self.btn_volver)

        self.setLayout(layout)

    def agregar(self):

        nombre = self.txt_nombre.text().strip()
        precio = self.txt_precio.text().strip()
        cantidad = self.txt_cantidad.text().strip()

        if not nombre or not precio or not cantidad:
            QMessageBox.warning(
                self, "Advertencia",
                "Completa todos los campos."
            )
            return

        try:
            precio_num = float(precio)
            cantidad_num = int(cantidad)

            if precio_num < 0 or cantidad_num < 0:
                raise ValueError

        except ValueError:
            QMessageBox.warning(
                self, "Error",
                "El precio debe ser un número válido y la cantidad un entero. Ambos deben ser positivos o cero."
            )
            return

        self.guardar_calback(
            nombre,
            str(precio_num),
            str(cantidad_num)
        )

        QMessageBox.information(
            self, "Éxito",
            "Producto agregado correctamente."
        )

        self.volver()

    def volver(self):
        self.volver_calback()
        self.close()