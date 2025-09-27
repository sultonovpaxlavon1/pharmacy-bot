import sys
import os
import pygame
import subprocess
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton, QHBoxLayout, QFrame,
    QFileDialog, QMessageBox, QScrollArea, QDateEdit, QDialog
)
from PyQt5.QtGui import QFont, QPalette, QColor, QPixmap
from PyQt5.QtCore import Qt, QPropertyAnimation, QRect, QEasingCurve, QTimer, QDate
from PyQt5.QtWidgets import QGraphicsDropShadowEffect
from docx import Document
import warnings

# ============================
# 🔇 Warninglarni yashirish
# ============================
warnings.filterwarnings("ignore", category=UserWarning, module='pygame.pkgdata')

# ============================
# 🔑 Parol
# ============================
PASSWORD_FILE = "password.txt"

if not os.path.exists(PASSWORD_FILE):
    with open(PASSWORD_FILE, "w") as f:
        f.write("1234")  # default password

with open(PASSWORD_FILE, "r") as f:
    PASSWORD = f.read().strip()

# ============================
# 🔑 Password oynasi
# ============================
class PasswordWindow(QWidget):
    def __init__(self):
        super().__init__()
        pygame.mixer.init()
        self.correct_sound = r"C:\Users\user\Desktop\Dorixona\sounds\correct_sounds.mp3"
        self.error_sound = r"C:\Users\user\Desktop\Dorixona\sounds\error_404.mp3"
        self.initUI()

    def initUI(self):
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.showFullScreen()

        # Orqa fon
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#141E30"))
        self.setPalette(palette)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        # Panel
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background-color: #1E1E2F;
                border: 2px solid #00FFAA;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setOffset(0, 0)
        shadow.setColor(QColor(0, 255, 170, 120))
        panel.setGraphicsEffect(shadow)

        panel_layout = QVBoxLayout()
        panel_layout.setAlignment(Qt.AlignCenter)

        # ❌ Close tugma
        top_bar = QHBoxLayout()
        top_bar.addStretch()
        close_btn = QPushButton("❌")
        close_btn.setFont(QFont("Arial", 18, QFont.Bold))
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: red;
                border: none;
            }
            QPushButton:hover {
                color: white;
            }
        """)
        close_btn.clicked.connect(self.close)
        top_bar.addWidget(close_btn)
        panel_layout.addLayout(top_bar)

        # Title
        title = QLabel("🔐 Kirish uchun parolni kiriting")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: white;")
        title.setAlignment(Qt.AlignCenter)
        panel_layout.addWidget(title)

        # Password input
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFont(QFont("Arial", 18))
        self.password_input.setFixedWidth(400)
        self.password_input.setStyleSheet("""
            QLineEdit {
                padding: 14px;
                border: 2px solid #00FFAA;
                background-color: #2B2B3D;
                color: white;
            }
        """)
        self.password_input.returnPressed.connect(self.check_password)
        panel_layout.addWidget(self.password_input, alignment=Qt.AlignCenter)

        # Status
        self.status_label = QLabel("")
        self.status_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("color: white;")
        panel_layout.addWidget(self.status_label)

        # Buttons
        button_layout = QHBoxLayout()

        save_btn = QPushButton("✅ Kirish")
        save_btn.setFont(QFont("Arial", 14, QFont.Bold))
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #00FFAA;
                color: black;
                padding: 14px 30px;
            }
            QPushButton:hover {
                background-color: #00CC88;
            }
        """)
        save_btn.clicked.connect(self.check_password)
        button_layout.addWidget(save_btn)

        help_btn = QPushButton("ℹ️ Yordam")
        help_btn.setFont(QFont("Arial", 14, QFont.Bold))
        help_btn.setStyleSheet("""
            QPushButton {
                background-color: #444444;
                color: white;
                padding: 14px 30px;
            }
            QPushButton:hover {
                background-color: #666666;
            }
        """)
        help_btn.clicked.connect(self.show_help)
        button_layout.addWidget(help_btn)

        panel_layout.addLayout(button_layout)
        panel.setLayout(panel_layout)
        layout.addWidget(panel, alignment=Qt.AlignCenter)
        self.setLayout(layout)

    def check_password(self):
        if self.password_input.text() == PASSWORD:
            self.play_correct_sound()
            self.animate_success()
        else:
            self.play_error_sound()
            self.animate_error()

    def play_correct_sound(self):
        try:
            pygame.mixer.music.load(self.correct_sound)
            pygame.mixer.music.play()
        except Exception as e:
            print("Ovoz yuklanmadi:", e)

    def play_error_sound(self):
        try:
            pygame.mixer.music.load(self.error_sound)
            pygame.mixer.music.play()
        except Exception as e:
            print("Ovoz yuklanmadi:", e)

    def animate_error(self):
        rect = self.password_input.geometry()
        anim = QPropertyAnimation(self.password_input, b"geometry")
        anim.setDuration(300)
        anim.setEasingCurve(QEasingCurve.InOutQuad)
        anim.setKeyValueAt(0, rect)
        anim.setKeyValueAt(0.25, QRect(rect.x() - 10, rect.y(), rect.width(), rect.height()))
        anim.setKeyValueAt(0.5, QRect(rect.x() + 10, rect.y(), rect.width(), rect.height()))
        anim.setKeyValueAt(0.75, QRect(rect.x() - 10, rect.y(), rect.width(), rect.height()))
        anim.setKeyValueAt(1, rect)
        anim.start()
        self.anim = anim

        self.password_input.setStyleSheet("""
            QLineEdit {
                padding: 14px;
                border: 2px solid #FF5555;
                background-color: #3B1E1E;
                color: white;
            }
        """)
        self.status_label.setText("❌ Parol noto‘g‘ri")
        self.status_label.setStyleSheet("color: #FF5555; font-size: 16px;")

    def animate_success(self):
        self.password_input.setStyleSheet("""
            QLineEdit {
                padding: 14px;
                border: 2px solid #00FF00;
                background-color: #1E2F1E;
                color: white;
            }
        """)
        self.status_label.setText("✅ Parol to‘g‘ri")
        self.status_label.setStyleSheet("color: #00FF00; font-size: 16px;")
        QTimer.singleShot(1500, self.open_registration)

    def open_registration(self):
        self.close()
        self.reg_window = RegistrationWindow()
        self.reg_window.showFullScreen()

    def show_help(self):
        help_window = QWidget()
        help_window.setWindowFlag(Qt.FramelessWindowHint)
        width, height = 676, 776
        help_window.resize(width, height)
        screen = QApplication.primaryScreen().geometry()
        help_window.move((screen.width() - width)//2, (screen.height() - height)//2)

        panel = QFrame(help_window)
        panel.setGeometry(0, 0, width, height)
        panel.setStyleSheet("""
            QFrame {
                background-color: #1E1E2F;
                border: 2px solid #00FFAA;
            }
        """)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setOffset(0, 0)
        shadow.setColor(QColor(0, 255, 170, 120))
        panel.setGraphicsEffect(shadow)

        vbox = QVBoxLayout(panel)
        vbox.setAlignment(Qt.AlignTop)

        # Close button
        close_btn = QPushButton("❌")
        close_btn.setFont(QFont("Arial", 18, QFont.Bold))
        close_btn.setFixedSize(40, 40)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: red;
                border: none;
            }
            QPushButton:hover {
                color: white;
            }
        """)
        close_btn.clicked.connect(help_window.close)
        top_bar = QHBoxLayout()
        top_bar.addStretch()
        top_bar.addWidget(close_btn)
        vbox.addLayout(top_bar)

        # QR kod
        qr_label = QLabel()
        img_path = os.path.join(os.path.dirname(__file__), "image", "taplink.png")
        pixmap = QPixmap(img_path)
        if not pixmap.isNull():
            qr_label.setPixmap(pixmap.scaled(350, 350, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        else:
            qr_label.setText("❌ QR kod topilmadi")
            qr_label.setStyleSheet("color: red; font-size: 18px;")
        vbox.addWidget(qr_label, alignment=Qt.AlignCenter)
        vbox.addSpacing(114)

        # Call button
        call_btn = QPushButton("📞 Telefon orqali bog‘lanish")
        call_btn.setFont(QFont("Arial", 16, QFont.Bold))
        call_btn.setStyleSheet("""
            QPushButton {
                background-color: #00FFAA;
                color: black;
                padding: 14px 30px;
            }
            QPushButton:hover {
                background-color: #00CC88;
            }
        """)
        call_btn.clicked.connect(lambda: webbrowser.open("tel:+998777544604"))
        vbox.addWidget(call_btn, alignment=Qt.AlignCenter)

        help_window.show()
        self.help_window = help_window


# ================= WORKER WIDGET =================
class WorkerWidget(QWidget):
    def __init__(self, name, email, date, parent_layout):
        super().__init__()
        self.parent_layout = parent_layout
        self.initUI(name, email, date)

    def initUI(self, name, email, date):
        layout = QHBoxLayout()
        self.name_input = QLineEdit(name)
        self.email_input = QLineEdit(email)
        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.fromString(date, "yyyy-MM-dd"))
        self.date_input.setCalendarPopup(True)
        self.edit_btn = QPushButton("✏️")
        self.delete_btn = QPushButton("🗑️")
        self.delete_btn.clicked.connect(self.remove_self)
        layout.addWidget(self.name_input)
        layout.addWidget(self.email_input)
        layout.addWidget(self.date_input)
        layout.addWidget(self.edit_btn)
        layout.addWidget(self.delete_btn)
        self.setLayout(layout)

    def remove_self(self):
        self.setParent(None)
        self.parent_layout.removeWidget(self)


# ================= ADD WORKER DIALOG =================
class AddWorkerDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setFixedSize(700, 400)
        self.setStyleSheet("""
            QWidget { background-color: #0d1117; color: #ffffff; font-size: 22px; }
            QLineEdit, QDateEdit { background-color: #161b22; border: 2px solid #30363d; border-radius: 12px; padding: 15px; color: #ffffff; font-size: 22px; }
            QPushButton { background-color: #1f6feb; color: white; border-radius: 12px; padding: 15px 25px; font-weight: bold; font-size: 22px; }
            QPushButton:hover { background-color: #1158c7; }
        """)
        layout = QVBoxLayout()
        layout.addWidget(QLabel("👤 F.I.Sh:"))
        self.name_input = QLineEdit()
        layout.addWidget(self.name_input)
        layout.addWidget(QLabel("📧 Email:"))
        self.email_input = QLineEdit()
        layout.addWidget(self.email_input)
        layout.addWidget(QLabel("📅 Qabul sanasi:"))
        self.date_input = QDateEdit()
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setCalendarPopup(True)
        layout.addWidget(self.date_input)
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("✅ Saqlash")
        self.cancel_btn = QPushButton("❌ Bekor qilish")
        self.cancel_btn.clicked.connect(self.reject)
        self.save_btn.clicked.connect(self.accept)
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.cancel_btn)
        layout.addLayout(btn_layout)
        self.setLayout(layout)

    def get_data(self):
        return (
            self.name_input.text().strip(),
            self.email_input.text().strip(),
            self.date_input.date().toString("yyyy-MM-dd")
        )


# ================= REGISTRATION WINDOW =================
class RegistrationWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dorixona Ro‘yxatdan O‘tkazish")
        self.initUI()

    def initUI(self):
        self.setStyleSheet("""
            QWidget { background-color: #0d1117; color: #ffffff; font-size: 18px; }
            QLineEdit { background-color: #161b22; border: 2px solid #30363d; border-radius: 10px; padding: 10px; color: #ffffff; font-size: 18px; }
            QPushButton { background-color: #1f6feb; color: white; border-radius: 10px; padding: 12px 20px; font-weight: bold; font-size: 18px; }
            QPushButton:hover { background-color: #1158c7; }
        """)
        main_layout = QVBoxLayout()
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Dorixona nomi")
        main_layout.addWidget(QLabel("🏥 Dorixona nomi:"))
        main_layout.addWidget(self.name_input)
        self.manager_input = QLineEdit()
        self.manager_input.setPlaceholderText("Rahbar ism familiya")
        main_layout.addWidget(QLabel("👤 Rahbar ism familiya:"))
        main_layout.addWidget(self.manager_input)

        # Logo
        logo_layout = QHBoxLayout()
        self.logo_label = QLabel("📂 Logotip: Tanlanmagan")
        self.logo_btn = QPushButton("PNG logotip tanlash")
        self.logo_btn.clicked.connect(self.choose_logo)
        self.logo_preview = QLabel()
        self.logo_preview.setFixedSize(100, 100)
        self.logo_preview.setStyleSheet("border: 2px dashed #30363d;")
        self.logo_preview.setAlignment(Qt.AlignCenter)
        logo_layout.addWidget(self.logo_label)
        logo_layout.addWidget(self.logo_btn)
        logo_layout.addWidget(self.logo_preview)
        main_layout.addLayout(logo_layout)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Dorixona elektron pochta")
        main_layout.addWidget(QLabel("📧 Dorixona email:"))
        main_layout.addWidget(self.email_input)

        # Workers scroll
        main_layout.addWidget(QLabel("👥 Dorixona ishchilari:"))
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.worker_container = QWidget()
        self.worker_layout = QVBoxLayout()
        self.worker_container.setLayout(self.worker_layout)
        self.scroll_area.setWidget(self.worker_container)
        main_layout.addWidget(self.scroll_area)

        # Buttons
        btn_layout = QHBoxLayout()
        self.add_worker_btn = QPushButton("➕ Yangi ishchi qo‘shish")
        self.add_worker_btn.clicked.connect(self.add_worker)
        btn_layout.addWidget(self.add_worker_btn)
        self.register_btn = QPushButton("✅ Ro‘yxatdan o‘tish")
        self.register_btn.clicked.connect(self.register)
        btn_layout.addWidget(self.register_btn)
        self.print_btn = QPushButton("🖨️ Word-ga chiqarish")
        self.print_btn.clicked.connect(self.export_workers)
        btn_layout.addWidget(self.print_btn)
        main_layout.addLayout(btn_layout)
        self.setLayout(main_layout)

    def choose_logo(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Logotip tanlash", "", "PNG Files (*.png)")
        if file_name:
            self.logo_label.setText(f"📂 Tanlangan: {file_name}")
            pixmap = QPixmap(file_name)
            scaled = pixmap.scaled(self.logo_preview.size(), Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.logo_preview.setPixmap(scaled)

    def add_worker(self):
        dialog = AddWorkerDialog()
        if dialog.exec_() == QDialog.Accepted:
            name, email, date = dialog.get_data()
            if name and email:
                worker = WorkerWidget(name, email, date, self.worker_layout)
                self.worker_layout.addWidget(worker)
            else:
                QMessageBox.warning(self, "⚠️ Xato", "Ishchi ma’lumotlari to‘liq kiritilmadi!")

    def register(self):
        dorixona = self.name_input.text()
        manager = self.manager_input.text()
        logo = self.logo_label.text()
        email = self.email_input.text()
        if not dorixona or not manager or "Tanlanmagan" in logo or not email:
            QMessageBox.warning(self, "⚠️ Xato", "Barcha maydonlarni to‘ldiring va logotipni tanlang!")
            return
        QMessageBox.information(self, "✅ Ro‘yxatdan o‘tish", f"Dorixona '{dorixona}' muvaffaqiyatli ro‘yxatdan o‘tdi!")

    def export_workers(self):
        doc = Document()
        doc.add_heading("Dorixona ishchilari ro‘yxati", 0)
        for i in range(self.worker_layout.count()):
            worker_widget = self.worker_layout.itemAt(i).widget()
            if worker_widget:
                name = worker_widget.name_input.text()
                email = worker_widget.email_input.text()
                date = worker_widget.date_input.date().toString("yyyy-MM-dd")
                doc.add_paragraph(f"{name} | {email} | {date}")
        save_path, _ = QFileDialog.getSaveFileName(self, "Word faylini saqlash", "", "Word Files (*.docx)")
        if save_path:
            if not save_path.endswith(".docx"):
                save_path += ".docx"
            doc.save(save_path)
            QMessageBox.information(self, "✅ Saqlandi", f"Fayl saqlandi: {save_path}")


# ============================
# 🔥 Dastur ishga tushirish
# ============================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = PasswordWindow()
    win.showFullScreen()
    sys.exit(app.exec())
