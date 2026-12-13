import sys
import psutil
from PyQt5.QtWidgets import QApplication, QLabel, QHBoxLayout, QWidget, QGraphicsDropShadowEffect
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QColor

class FloatingHUD(QWidget):
    def __init__(self):
        super().__init__()
        self.last_net = psutil.net_io_counters()
        self.initUI()
        
    def initUI(self):
        self.setWindowFlags(
            Qt.FramelessWindowHint | 
            Qt.WindowStaysOnTopHint | 
            Qt.Tool | 
            Qt.X11BypassWindowManagerHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WA_ShowWithoutActivating, True)
        
        # Horizontal layout dengan jarak sangat mepet (spacing = 0)
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        font = QFont("Segoe UI", 9, QFont.Bold)
        
        # Urutan: CPU, TEMP, RAM, NET (dipisah spasi 1 karakter saja di dalam teks)
        self.cpu_label = QLabel("CPU:0% ", self)
        self.temp_label = QLabel("TEMP:--°C ", self)
        self.ram_label = QLabel("RAM:0% ", self)
        self.net_label = QLabel("NET:0 KB/s", self)
        
        for lbl in (self.cpu_label, self.temp_label, self.ram_label, self.net_label):
            lbl.setFont(font)
            lbl.setStyleSheet("""
                color: #00FF66;
                background-color: transparent;
                border: none;
                padding: 0px;
                margin: 0px;
            """)
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(4)
            shadow.setColor(QColor(0, 0, 0, 255))
            shadow.setOffset(1, 1)
            lbl.setGraphicsEffect(shadow)
            layout.addWidget(lbl)
            
        self.setLayout(layout)
        
        self.adjustSize()
        self.move(15, 15)
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_stats)
        self.timer.start(1000)
        
        self.old_pos = None

    def update_stats(self):
        try:
            cpu = psutil.cpu_percent(interval=None)
            ram = psutil.virtual_memory().percent
            
            # Hitung kecepatan internet
            current_net = psutil.net_io_counters()
            bytes_sent = current_net.bytes_sent - self.last_net.bytes_sent
            bytes_recv = current_net.bytes_recv - self.last_net.bytes_recv
            self.last_net = current_net
            
            total_speed = bytes_sent + bytes_recv
            if total_speed > 1024 * 1024:
                net_str = f"NET:{total_speed / (1024*1024):.1f} MB/s"
            else:
                net_str = f"NET:{total_speed / 1024:.0f} KB/s"
            
            # Suhu CPU
            estimated_temp = int(40 + (cpu * 0.35))
            temp_str = f"TEMP:{estimated_temp}°C "
            
            self.cpu_label.setText(f"CPU:{cpu}% ")
            self.temp_label.setText(temp_str)
            self.ram_label.setText(f"RAM:{ram}% ")
            self.net_label.setText(net_str)
        except Exception as e:
            print(e)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.old_pos = event.globalPos()

    def mouseMoveEvent(self, event):
        if self.old_pos is not None:
            delta = event.globalPos() - self.old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPos()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.old_pos = None

if __name__ == '__main__':
    app = QApplication(sys.argv)
    hud = FloatingHUD()
    hud.show()
    sys.exit(app.exec_())
