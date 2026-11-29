import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit

class Asistente(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
        )
        self.resize(560, 420)

        # Texto de arriba
        self.etiqueta = QLabel("Hola, soy Claw ¿Qué hacemos hoy?")
        self.etiqueta.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        self.etiqueta.setStyleSheet("font-size: 22px; padding: 10px;")
        

        # Caja de escribir
        self.caja = QLineEdit()
        self.caja.returnPressed.connect(self.al_pulsar_enter)

        # texto usuario
        self.user_txt = [""]
        self.user_txt.append(self.caja)
        self.user_txt_print = QLabel(str(self.user_txt[-1]))
        self.user_txt_print.setAlignment(Qt.AlignLeft | Qt.AlignHcenter)
        self.user_txt_print.setStyleSheet("font-size: 18px; padding: 8px;")


        # Layout
        layout = QVBoxLayout(self)
        layout.addWidget(self.etiqueta, 1)
        layout.addWidget(self.caja)

        self.colocar_en_esquina()

    def al_pulsar_enter(self):
        texto = self.caja.text()
        print("Escrito:", texto)
        self.text_usr = QLabel(f"Usuario: {texto}")
        self.caja.clear()

    def colocar_en_esquina(self):
        zona = QApplication.primaryScreen().availableGeometry()
        x = zona.right() - self.width() - 10
        y = zona.top() + 30
        self.move(x, y)

    def keyPressEvent(self, evento):
            if evento.key() == Qt.Key_Escape:
                self.close()


app = QApplication.instance() or QApplication(sys.argv)
ventana = Asistente()
ventana.show()
app.exec()   # sin sys.exit(...)