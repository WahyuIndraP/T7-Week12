import matplotlib
matplotlib.use('Qt5Agg')
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import QWidget, QVBoxLayout

class SalesChart(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)
        
    def update_bar_chart(self, df):
        self.figure.clear()
        if df.empty:
            self.canvas.draw()
            return
            
        ax = self.figure.add_subplot(111)
        sales_by_category = df.groupby('category')['total'].sum()
        sales_by_category.plot(kind='bar', ax=ax, color='skyblue')
        
        ax.set_title('Total Sales by Category')
        ax.set_xlabel('Category')
        ax.set_ylabel('Total Sales ($)')
        self.figure.tight_layout()
        self.canvas.draw()
        
    def update_pie_chart(self, df):
        self.figure.clear()
        if df.empty:
            self.canvas.draw()
            return
            
        ax = self.figure.add_subplot(111)
        sales_by_category = df.groupby('category')['total'].sum()
        sales_by_category.plot(kind='pie', ax=ax, autopct='%1.1f%%', startangle=90)
        
        ax.set_ylabel('')
        ax.set_title('Sales Distribution by Category')
        self.figure.tight_layout()
        self.canvas.draw()
        
    def export_chart(self, filename):
        self.figure.savefig(filename)
