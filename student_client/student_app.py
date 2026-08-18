import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QFrame,
    QMessageBox,
)

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


class StudentApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("SmartLab - Student Application")
        self.setMinimumSize(850, 600)

        self.student_id = ""
        self.student_name = ""

        self.build_ui()

    def build_ui(self):

        self.setStyleSheet("""
            QWidget {
                font-family: Segoe UI;
                background: #f5f7fb;
                color: #172033;
            }

            QFrame#header {
                background: #111827;
            }

            QLabel#logo {
                color: white;
                font-size: 24px;
                font-weight: bold;
            }

            QLabel#status {
                color: #22c55e;
                font-weight: bold;
            }

            QFrame#card {
                background: white;
                border-radius: 15px;
            }

            QLabel#title {
                font-size: 26px;
                font-weight: bold;
            }

            QLabel#subtitle {
                color: #64748b;
                font-size: 14px;
            }

            QLineEdit {
                background: white;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
            }

            QPushButton#connect {
                background: #2563eb;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
            }

            QPushButton#connect:hover {
                background: #1d4ed8;
            }

            QLabel#active {
                color: #16a34a;
                font-size: 18px;
                font-weight: bold;
            }

            QLabel#announcement {
                background: #eff6ff;
                border-radius: 8px;
                padding: 15px;
                color: #1e40af;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(30, 25, 30, 25)

        # =========================
        # HEADER
        # =========================

        header = QFrame()
        header.setObjectName("header")

        header_layout = QHBoxLayout(header)

        logo = QLabel("SmartLab")
        logo.setObjectName("logo")

        self.connection_status = QLabel(
            "● Server Connected"
        )
        self.connection_status.setObjectName("status")

        header_layout.addWidget(logo)
        header_layout.addStretch()
        header_layout.addWidget(self.connection_status)

        main_layout.addWidget(header)

        main_layout.addSpacing(25)

        # =========================
        # WELCOME
        # =========================

        title = QLabel("Student Laboratory")
        title.setObjectName("title")

        subtitle = QLabel(
            "Connect to your laboratory session"
        )
        subtitle.setObjectName("subtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        main_layout.addSpacing(20)

        # =========================
        # LOGIN CARD
        # =========================

        login_card = QFrame()
        login_card.setObjectName("card")

        login_layout = QVBoxLayout(login_card)

        login_title = QLabel("Student Information")

        login_title.setFont(
            QFont(
                "Segoe UI",
                18,
                QFont.Bold
            )
        )

        login_layout.addWidget(login_title)

        login_layout.addSpacing(10)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(
            "Enter your name"
        )

        login_layout.addWidget(
            self.name_input
        )

        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText(
            "Enter Student ID"
        )

        login_layout.addWidget(
            self.id_input
        )

        login_layout.addSpacing(10)

        connect_button = QPushButton(
            "Connect to Lab"
        )

        connect_button.setObjectName(
            "connect"
        )

        connect_button.clicked.connect(
            self.connect_student
        )

        login_layout.addWidget(
            connect_button
        )

        main_layout.addWidget(login_card)

        main_layout.addSpacing(20)

        # =========================
        # SESSION CARD
        # =========================

        session_card = QFrame()
        session_card.setObjectName("card")

        session_layout = QVBoxLayout(
            session_card
        )

        session_title = QLabel(
            "🧪 Current Lab Session"
        )

        session_title.setFont(
            QFont(
                "Segoe UI",
                18,
                QFont.Bold
            )
        )

        session_layout.addWidget(
            session_title
        )

        self.student_label = QLabel(
            "Student: Not connected"
        )

        session_layout.addWidget(
            self.student_label
        )

        self.id_label = QLabel(
            "ID: ---"
        )

        session_layout.addWidget(
            self.id_label
        )

        self.active_label = QLabel(
            "● Waiting for connection"
        )

        self.active_label.setObjectName(
            "active"
        )

        session_layout.addWidget(
            self.active_label
        )

        main_layout.addWidget(
            session_card
        )

        main_layout.addSpacing(20)

        # =========================
        # ANNOUNCEMENT
        # =========================

        announcement_card = QFrame()
        announcement_card.setObjectName(
            "card"
        )

        announcement_layout = QVBoxLayout(
            announcement_card
        )

        announcement_title = QLabel(
            "📢 Teacher Announcement"
        )

        announcement_title.setFont(
            QFont(
                "Segoe UI",
                17,
                QFont.Bold
            )
        )

        announcement_layout.addWidget(
            announcement_title
        )

        self.announcement = QLabel(
            "No announcements yet."
        )

        self.announcement.setObjectName(
            "announcement"
        )

        announcement_layout.addWidget(
            self.announcement
        )

        main_layout.addWidget(
            announcement_card
        )

        main_layout.addStretch()

        footer = QLabel(
            "SmartLab v1.0 • College LAN Mode"
        )

        footer.setAlignment(
            Qt.AlignCenter
        )

        footer.setStyleSheet(
            "color:#94a3b8;"
        )

        main_layout.addWidget(
            footer
        )

    def connect_student(self):

        name = self.name_input.text().strip()
        student_id = self.id_input.text().strip()

        if not name or not student_id:

            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter your name and Student ID."
            )

            return

        self.student_name = name
        self.student_id = student_id

        self.student_label.setText(
            f"Student: {name}"
        )

        self.id_label.setText(
            f"ID: {student_id}"
        )

        self.active_label.setText(
            "● Active"
        )

        self.connection_status.setText(
            "● Connected to Lab"
        )

        self.announcement.setText(
            "Welcome to the SmartLab practical session. "
            "Please complete today's practical before the session ends."
        )

        QMessageBox.information(
            self,
            "Connected",
            f"Welcome {name}!\n\n"
            f"Student ID: {student_id}\n"
            "You are connected to the lab session."
        )


def main():

    app = QApplication(sys.argv)

    window = StudentApp()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()