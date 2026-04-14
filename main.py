import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QPushButton
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl

class Navigateur(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mon Navigateur")
        self.setGeometry(100, 100, 1200, 800)

        # Moteur web EN PREMIER
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("https://www.google.com"))
        self.setCentralWidget(self.browser)

        # Barre d'outils
        toolbar = QToolBar()
        self.addToolBar(toolbar)

        # Bouton retour
        btn_retour = QPushButton("◀")
        btn_retour.clicked.connect(self.browser.back)
        toolbar.addWidget(btn_retour)

        # Bouton avancer
        btn_avancer = QPushButton("▶")
        btn_avancer.clicked.connect(self.browser.forward)
        toolbar.addWidget(btn_avancer)

        # Bouton recharger
        btn_reload = QPushButton("🔄")
        btn_reload.clicked.connect(self.browser.reload)
        toolbar.addWidget(btn_reload)

        # Barre d'URL
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate)
        toolbar.addWidget(self.url_bar)

        self.browser.urlChanged.connect(self.update_url)

    def navigate(self):
        url = self.url_bar.text()
        if not url.startswith("http"):
            url = "https://" + url
        self.browser.setUrl(QUrl(url))

    def update_url(self, url):
        self.url_bar.setText(url.toString())

app = QApplication(sys.argv)
window = Navigateur()
window.show()
sys.exit(app.exec_())