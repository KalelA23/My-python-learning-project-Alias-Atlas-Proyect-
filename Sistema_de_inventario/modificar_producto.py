from PyQt5.QtWidgets import (
    QWidget, QLabel,
    QVBoxLayout,
    QPushButton, QLineEdit,
    QMessageBox
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class ModificarProducto(QWidget):

    def __init__(self, volver_calback, tabla):
        super().__init__()

        self.volver_calback = volver_calback
        self.tabla = tabla

        self.setWindowTitle("Modificar producto")
        self.setGeometry(200, 200, 450, 400)

        self.titulo = QLabel("MODIFICAR PRODUCTO")
        self.titulo.setFont(QFont("Times", 18, QFont.Bold))

        self.lbl_nombre = QLabel("Nombre del producto:")
        self.txt_nombre = QLineEdit()

        self.lbl_precio = QLabel("Nuevo precio:")
        self.txt_precio = QLineEdit()

        self.lbl_cantidad = QLabel("Nueva cantidad:")
        self.txt_cantidad = QLineEdit()

        self.btn_modificar = QPushButton("MODIFICAR PRODUCTO")
        self.btn_modificar.clicked.connect(self.modificar)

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

        layout.addWidget(self.btn_modificar)
        layout.addWidget(self.btn_volver)

        self.setLayout(layout)

    def modificar(self):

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
                "Ingresa un precio válido y una cantidad entera. Ambos deben ser positivos o cero."
            )
            return

        for fila in range(self.tabla.rowCount()):

            item = self.tabla.item(fila, 0)

            if item and item.text().lower() == nombre.lower():

                self.tabla.setItem(
                    fila, 1,
                    self.tabla.item(fila, 1).__class__(str(precio_num))
                )

                self.tabla.setItem(
                    fila, 2,
                    self.tabla.item(fila, 2).__class__(str(cantidad_num))
                )

                QMessageBox.information(
                    self, "Éxito",
                    "Producto modificado correctamente."
                )
                return

        QMessageBox.warning(
            self, "No encontrado",
            "No existe un producto con ese nombre."
        )

    def volver(self):
        self.volver_calback()
        self.close()