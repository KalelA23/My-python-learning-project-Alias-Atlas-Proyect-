from PyQt5.QtWidgets import (
    QWidget, QLabel,
    QVBoxLayout,
    QTableWidget, QTableWidgetItem,
    QPushButton, QHeaderView,
    QMessageBox
)

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from agregar_producto import AgregarProducto
from eliminar_producto import EliminarProducto
from buscar_producto import BuscarProducto
from modificar_producto import ModificarProducto


class Inventario(QWidget):

    def __init__(self, volver_calback):
        super().__init__()

        self.volver_calback = volver_calback

        self.setWindowTitle("Inventario Atlas")
        self.setGeometry(200, 200, 750, 450)

        # Título
        self.titulo = QLabel("INVENTARIO ATLAS")
        self.titulo.setFont(QFont("Times", 16, QFont.Bold))

        # Tabla
        self.tabla = QTableWidget()

        self.tabla.setFixedSize(700, 200)
        self.tabla.setRowCount(0)
        self.tabla.setColumnCount(3)

        self.tabla.setHorizontalHeaderLabels([
            "PRODUCTO",
            "PRECIO",
            "CANTIDAD"
        ])

        self.tabla.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        # Botones
        self.btn_volver = QPushButton("VOLVER")
        self.btn_volver.clicked.connect(self.volver)

        self.btn_agregar_producto = QPushButton("Agregar producto")
        self.btn_agregar_producto.clicked.connect(self.agregar)

        self.btn_eliminar_producto = QPushButton("Eliminar producto")
        self.btn_eliminar_producto.clicked.connect(self.eliminar)

        self.btn_buscar_producto = QPushButton("Buscar producto")
        self.btn_buscar_producto.clicked.connect(self.buscar)

        self.btn_modificar_producto = QPushButton("Modificar producto")
        self.btn_modificar_producto.clicked.connect(self.modificar)

        # Diseño
        layout = QVBoxLayout()

        layout.addWidget(
            self.titulo,
            alignment=Qt.AlignCenter
        )

        layout.addWidget(self.tabla)

        layout.addWidget(self.btn_agregar_producto)
        layout.addWidget(self.btn_eliminar_producto)
        layout.addWidget(self.btn_buscar_producto)
        layout.addWidget(self.btn_modificar_producto)
        layout.addWidget(self.btn_volver)

        self.setLayout(layout)

    # Volver al menú principal
    def volver(self):
        self.volver_calback()
        self.close()

    # Mostrar inventario
    def mostrar_inventario(self):
        self.show()

    # Agregar producto
    def agregar(self):

        self.hide()

        self.ventana_secundaria = AgregarProducto(
            self.mostrar_inventario,
            self.guardar_producto
        )

        self.ventana_secundaria.show()

    # Guardar producto
    def guardar_producto(self, nombre, precio, cantidad):

        # Evitar productos duplicados
        for fila in range(self.tabla.rowCount()):

            item = self.tabla.item(fila, 0)

            if item and item.text().lower() == nombre.lower():

                QMessageBox.warning(
                    self,
                    "Producto existente",
                    "Ya existe un producto con ese nombre."
                )
                return

        fila = self.tabla.rowCount()

        self.tabla.insertRow(fila)

        self.tabla.setItem(
            fila, 0,
            QTableWidgetItem(nombre)
        )

        self.tabla.setItem(
            fila, 1,
            QTableWidgetItem(precio)
        )

        self.tabla.setItem(
            fila, 2,
            QTableWidgetItem(cantidad)
        )

    # Eliminar producto
    def eliminar(self):

        self.hide()

        self.ventana_secundaria = EliminarProducto(
            self.mostrar_inventario,
            self.tabla
        )

        self.ventana_secundaria.show()

    # Buscar producto
    def buscar(self):

        self.hide()

        self.ventana_secundaria = BuscarProducto(
            self.mostrar_inventario,
            self.tabla
        )

        self.ventana_secundaria.show()

    # Modificar producto
    def modificar(self):

        self.hide()

        self.ventana_secundaria = ModificarProducto(
            self.mostrar_inventario,
            self.tabla
        )

        self.ventana_secundaria.show()