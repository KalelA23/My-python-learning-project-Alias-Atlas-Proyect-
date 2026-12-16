from PyQt5.QtWidgets import (
    QWidget, QLabel,
    QVBoxLayout,
    QPushButton, QLineEdit,
    QMessageBox
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class EliminarProducto(QWidget):

    def __init__(self, volver_calback, tabla):
        super().__init__()

        self.volver_calback = volver_calback
        self.tabla = tabla

        self.setWindowTitle("Eliminar producto")
        self.setGeometry(200, 200, 450, 300)

        # Título
        self.titulo = QLabel("ELIMINAR PRODUCTO")
        self.titulo.setFont(QFont("Times", 18, QFont.Bold))

        # Nombre del producto
        self.lbl_nombre = QLabel("Nombre del producto:")
        self.txt_nombre = QLineEdit()
        self.txt_nombre.setPlaceholderText("Ingrese el nombre del producto")

        # Botones
        self.btn_eliminar = QPushButton("ELIMINAR PRODUCTO")
        self.btn_eliminar.clicked.connect(self.eliminar)

        self.btn_volver = QPushButton("VOLVER AL INVENTARIO")
        self.btn_volver.clicked.connect(self.volver)

        # Diseño
        layout = QVBoxLayout()

        layout.addWidget(self.titulo, alignment=Qt.AlignCenter)

        layout.addWidget(self.lbl_nombre)
        layout.addWidget(self.txt_nombre)

        layout.addWidget(self.btn_eliminar)
        layout.addWidget(self.btn_volver)

        self.setLayout(layout)

    # Eliminar producto
    def eliminar(self):

        nombre = self.txt_nombre.text().strip()

        if not nombre:
            QMessageBox.warning(
                self,
                "Advertencia",
                "Ingrese el nombre del producto."
            )
            return

        encontrado = False

        for fila in range(self.tabla.rowCount()):

            item = self.tabla.item(fila, 0)

            if item and item.text().lower() == nombre.lower():

                respuesta = QMessageBox.question(
                    self,
                    "Confirmar eliminación",
                    f"¿Desea eliminar el producto {nombre}?",
                    QMessageBox.Yes | QMessageBox.No
                )

                if respuesta == QMessageBox.Yes:
                    self.tabla.removeRow(fila)

                    QMessageBox.information(
                        self,
                        "Producto eliminado",
                        "El producto se eliminó correctamente."
                    )

                encontrado = True
                break

        if not encontrado:
            QMessageBox.warning(
                self,
                "Producto no encontrado",
                "No existe un producto con ese nombre."
            )

    # Volver al inventario
    def volver(self):
        self.volver_calback()
        self.close()