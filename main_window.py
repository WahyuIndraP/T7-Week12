# Nama    : Wahyu Indra Purnama
# Kelas   : 6c
# NIM     : F1D02410099

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QComboBox, QLabel, QFileDialog, QMessageBox, QLineEdit, QFormLayout, QDialog, QHeaderView
from PySide6.QtCore import Qt
import data_manager
from charts import SalesChart

class SaleDialog(QDialog):
    def __init__(self, parent=None, sale_data=None):
        super().__init__(parent)
        self.setWindowTitle("Sale Details")
        self.layout = QFormLayout(self)

        self.date_input = QLineEdit()
        self.category_input = QLineEdit()
        self.product_input = QLineEdit()
        self.quantity_input = QLineEdit()
        self.price_input = QLineEdit()

        self.layout.addRow("Date (YYYY-MM-DD):", self.date_input)
        self.layout.addRow("Category:", self.category_input)
        self.layout.addRow("Product:", self.product_input)
        self.layout.addRow("Quantity:", self.quantity_input)
        self.layout.addRow("Price:", self.price_input)

        self.save_btn = QPushButton("Save")
        self.save_btn.clicked.connect(self.accept)
        self.layout.addWidget(self.save_btn)

        if sale_data:
            self.date_input.setText(str(sale_data[1]))
            self.category_input.setText(str(sale_data[2]))
            self.product_input.setText(str(sale_data[3]))
            self.quantity_input.setText(str(sale_data[4]))
            self.price_input.setText(str(sale_data[5]))

    def get_data(self):
        return (
            self.date_input.text(),
            self.category_input.text(),
            self.product_input.text(),
            int(self.quantity_input.text()),
            float(self.price_input.text())
        )

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sales Dashboard")
        self.resize(1000, 600)

        data_manager.initialize_database()

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)

        self.setup_controls()

        self.content_layout = QHBoxLayout()
        self.main_layout.addLayout(self.content_layout)

        self.setup_table()

        self.setup_chart()

        self.load_data()

    def setup_controls(self):
        control_layout = QHBoxLayout()

        # Filter
        control_layout.addWidget(QLabel("Filter Category:"))
        self.category_combo = QComboBox()
        self.category_combo.addItems(data_manager.get_categories())
        self.category_combo.currentTextChanged.connect(self.load_data)
        control_layout.addWidget(self.category_combo)

        # Chart Type
        control_layout.addWidget(QLabel("Chart Type:"))
        self.chart_type_combo = QComboBox()
        self.chart_type_combo.addItems(["Bar Chart", "Pie Chart"])
        self.chart_type_combo.currentTextChanged.connect(self.update_chart)
        control_layout.addWidget(self.chart_type_combo)

        # Buttons
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(self.load_data)
        control_layout.addWidget(self.refresh_btn)

        self.export_btn = QPushButton("Export Chart")
        self.export_btn.clicked.connect(self.export_chart)
        control_layout.addWidget(self.export_btn)

        control_layout.addStretch()
        self.main_layout.addLayout(control_layout)

        # CRUD Controls
        crud_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Data")
        self.add_btn.clicked.connect(self.add_data)
        self.edit_btn = QPushButton("Edit Data")
        self.edit_btn.clicked.connect(self.edit_data)
        self.del_btn = QPushButton("Delete Data")
        self.del_btn.clicked.connect(self.delete_data)

        crud_layout.addWidget(self.add_btn)
        crud_layout.addWidget(self.edit_btn)
        crud_layout.addWidget(self.del_btn)
        crud_layout.addStretch()
        self.main_layout.addLayout(crud_layout)

    def setup_table(self):
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Date", "Category", "Product", "Quantity", "Price", "Total"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.content_layout.addWidget(self.table, stretch=1)

    def setup_chart(self):
        self.chart_widget = SalesChart()
        self.content_layout.addWidget(self.chart_widget, stretch=1)

    def load_data(self):
        category = self.category_combo.currentText()
        df = data_manager.get_all_data(category)

        self.table.setRowCount(0)
        for i, row in df.iterrows():
            self.table.insertRow(i)
            for j, val in enumerate(row):
                item = QTableWidgetItem(str(val))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(i, j, item)

        self.current_df = df
        self.update_chart()

        # Update filter categories
        current_filter = self.category_combo.currentText()
        self.category_combo.blockSignals(True)
        self.category_combo.clear()
        self.category_combo.addItems(data_manager.get_categories())
        self.category_combo.setCurrentText(current_filter)
        self.category_combo.blockSignals(False)

    def update_chart(self):
        chart_type = self.chart_type_combo.currentText()
        if chart_type == "Bar Chart":
            self.chart_widget.update_bar_chart(self.current_df)
        else:
            self.chart_widget.update_pie_chart(self.current_df)

    def export_chart(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Save Chart", "", "PNG Files (*.png)")
        if filename:
            self.chart_widget.export_chart(filename)
            QMessageBox.information(self, "Success", f"Chart exported to {filename}")

    def get_selected_row_data(self):
        selected_items = self.table.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Warning", "Please select a row first.")
            return None
        row = selected_items[0].row()
        return [self.table.item(row, col).text() for col in range(self.table.columnCount())]

    def add_data(self):
        dialog = SaleDialog(self)
        if dialog.exec():
            try:
                date, cat, prod, qty, price = dialog.get_data()
                data_manager.add_sale(date, cat, prod, qty, price)
                self.load_data()
            except ValueError:
                QMessageBox.critical(self, "Error", "Invalid input data types.")

    def edit_data(self):
        row_data = self.get_selected_row_data()
        if not row_data: return

        sale_id = int(row_data[0])
        dialog = SaleDialog(self, row_data)
        if dialog.exec():
            try:
                date, cat, prod, qty, price = dialog.get_data()
                data_manager.update_sale(sale_id, date, cat, prod, qty, price)
                self.load_data()
            except ValueError:
                QMessageBox.critical(self, "Error", "Invalid input data types.")

    def delete_data(self):
        row_data = self.get_selected_row_data()
        if not row_data: return

        reply = QMessageBox.question(self, "Confirm Delete",
                                     f"Are you sure you want to delete ID {row_data[0]}?",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            data_manager.delete_sale(int(row_data[0]))
            self.load_data()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())