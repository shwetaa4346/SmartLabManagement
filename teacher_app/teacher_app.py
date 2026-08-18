import sys
import random
from datetime import datetime

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QTableWidget,
    QTableWidgetItem,
    QStackedWidget,
    QLineEdit,
    QTextEdit,
    QMessageBox,
    QProgressBar,
    QComboBox,
    QHeaderView,
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


# ============================================================
# SMART LAB MANAGEMENT SYSTEM
# Teacher + Student Integrated Demonstration Application
# ============================================================

class SmartLabApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "SmartLab Management System"
        )

        self.setMinimumSize(1250, 780)

        self.lab_running = True
        self.student_count = 24
        self.active_count = 18
        self.idle_count = 4
        self.offline_count = 2

        self.students = [
            ["Aarav Sharma", "STU001", "Active", "VS Code", "Writing Python code"],
            ["Priya Patil", "STU002", "Active", "Chrome", "Reading documentation"],
            ["Rahul Mehta", "STU003", "Active", "VS Code", "Running practical"],
            ["Neha Joshi", "STU004", "Idle", "—", "Idle for 4 minutes"],
            ["Rohan Shah", "STU005", "Active", "GitHub", "Repository activity"],
            ["Sneha More", "STU006", "Idle", "—", "Idle for 7 minutes"],
            ["Aditya Kulkarni", "STU007", "Active", "PyCharm", "Debugging program"],
            ["Isha Desai", "STU008", "Active", "VS Code", "Writing code"],
        ]

        self.build_styles()
        self.build_interface()

        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self.update_clock)
        self.clock_timer.start(1000)

        self.activity_timer = QTimer()
        self.activity_timer.timeout.connect(self.simulate_activity)
        self.activity_timer.start(5000)

        self.update_clock()
        self.refresh_student_table()

    # ========================================================
    # STYLING
    # ========================================================

    def build_styles(self):

        self.setStyleSheet("""
            * {
                font-family: "Segoe UI";
            }

            QMainWindow {
                background: #f4f7fb;
            }

            QWidget {
                color: #172033;
            }

            QFrame#sidebar {
                background: #111827;
                border: none;
            }

            QLabel#logo {
                color: white;
                font-size: 25px;
                font-weight: bold;
            }

            QLabel#logoSub {
                color: #94a3b8;
                font-size: 11px;
            }

            QPushButton#navButton {
                background: transparent;
                color: #cbd5e1;
                border: none;
                border-radius: 8px;
                padding: 13px;
                text-align: left;
                font-size: 14px;
            }

            QPushButton#navButton:hover {
                background: #1f2937;
                color: white;
            }

            QPushButton#navButtonActive {
                background: #2563eb;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 13px;
                text-align: left;
                font-size: 14px;
                font-weight: bold;
            }

            QLabel#pageTitle {
                font-size: 27px;
                font-weight: bold;
            }

            QLabel#pageSubTitle {
                color: #64748b;
                font-size: 13px;
            }

            QFrame#topbar {
                background: white;
                border-radius: 12px;
            }

            QFrame#card {
                background: white;
                border-radius: 12px;
                border: 1px solid #e8edf4;
            }

            QLabel#cardTitle {
                color: #64748b;
                font-size: 12px;
            }

            QLabel#cardValue {
                color: #172033;
                font-size: 27px;
                font-weight: bold;
            }

            QLabel#green {
                color: #16a34a;
                font-weight: bold;
            }

            QLabel#orange {
                color: #d97706;
                font-weight: bold;
            }

            QLabel#red {
                color: #dc2626;
                font-weight: bold;
            }

            QPushButton#primary {
                background: #2563eb;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 11px 17px;
                font-weight: bold;
            }

            QPushButton#primary:hover {
                background: #1d4ed8;
            }

            QPushButton#success {
                background: #16a34a;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 11px 17px;
                font-weight: bold;
            }

            QPushButton#danger {
                background: #dc2626;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 11px 17px;
                font-weight: bold;
            }

            QPushButton#warn {
                background: #f59e0b;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 11px 17px;
                font-weight: bold;
            }

            QPushButton#secondary {
                background: #eef2ff;
                color: #3730a3;
                border: none;
                border-radius: 7px;
                padding: 11px 17px;
                font-weight: bold;
            }

            QTableWidget {
                background: white;
                border: none;
                gridline-color: #edf1f5;
                border-radius: 10px;
                selection-background-color: #dbeafe;
                selection-color: #172033;
            }

            QHeaderView::section {
                background: #f8fafc;
                color: #64748b;
                padding: 11px;
                border: none;
                font-weight: bold;
            }

            QLineEdit {
                background: white;
                border: 1px solid #d5dce7;
                border-radius: 7px;
                padding: 10px;
            }

            QTextEdit {
                background: white;
                border: 1px solid #d5dce7;
                border-radius: 7px;
                padding: 10px;
            }

            QComboBox {
                background: white;
                border: 1px solid #d5dce7;
                border-radius: 7px;
                padding: 10px;
            }

            QProgressBar {
                border: none;
                background: #e8edf4;
                border-radius: 5px;
                height: 9px;
                text-align: center;
            }

            QProgressBar::chunk {
                background: #2563eb;
                border-radius: 5px;
            }

            QLabel#studentScreen {
                background: #0f172a;
                color: #94a3b8;
                border-radius: 10px;
                font-size: 20px;
            }

            QLabel#announcement {
                background: #eff6ff;
                color: #1e40af;
                border-radius: 8px;
                padding: 14px;
            }
        """)

    # ========================================================
    # MAIN INTERFACE
    # ========================================================

    def build_interface(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ---------------- SIDEBAR ----------------

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(225)

        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(14, 25, 14, 20)

        logo = QLabel("SmartLab")
        logo.setObjectName("logo")

        logo_sub = QLabel(
            "SMART LAB MANAGEMENT SYSTEM"
        )
        logo_sub.setObjectName("logoSub")

        side_layout.addWidget(logo)
        side_layout.addWidget(logo_sub)
        side_layout.addSpacing(28)

        self.nav_buttons = []

        navigation = [
            ("🏠   Dashboard", self.show_dashboard),
            ("👨‍🎓   Students", self.show_students),
            ("🖥   Screen Monitor", self.show_monitor),
            ("📡   Broadcast", self.show_broadcast),
            ("📢   Announcements", self.show_announcements),
            ("📁   File Sharing", self.show_files),
            ("📊   Analytics", self.show_analytics),
            ("🤖   AI Reports", self.show_ai_reports),
            ("⚙   Settings", self.show_settings),
        ]

        for text, function in navigation:

            button = QPushButton(text)
            button.setObjectName("navButton")

            button.clicked.connect(function)

            side_layout.addWidget(button)
            self.nav_buttons.append(button)

        side_layout.addStretch()

        lan_status = QLabel(
            "●  LAN SERVER ONLINE\n\n"
            "SmartLab v1.0"
        )

        lan_status.setStyleSheet(
            "color:#94a3b8; font-size:11px;"
        )

        side_layout.addWidget(lan_status)

        # ---------------- CONTENT ----------------

        content = QWidget()

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(
            25, 22, 25, 20
        )

        # Top bar

        topbar = QFrame()
        topbar.setObjectName("topbar")

        top_layout = QHBoxLayout(topbar)

        self.page_title = QLabel(
            "Teacher Dashboard"
        )
        self.page_title.setObjectName(
            "pageTitle"
        )

        self.clock_label = QLabel()
        self.clock_label.setStyleSheet(
            "color:#64748b; font-size:13px;"
        )

        top_layout.addWidget(
            self.page_title
        )

        top_layout.addStretch()

        top_layout.addWidget(
            self.clock_label
        )

        content_layout.addWidget(topbar)
        content_layout.addSpacing(18)

        # Stack

        self.stack = QStackedWidget()

        self.dashboard_page = self.create_dashboard_page()
        self.students_page = self.create_students_page()
        self.monitor_page = self.create_monitor_page()
        self.broadcast_page = self.create_broadcast_page()
        self.announcement_page = self.create_announcement_page()
        self.files_page = self.create_files_page()
        self.analytics_page = self.create_analytics_page()
        self.ai_page = self.create_ai_page()
        self.settings_page = self.create_settings_page()

        pages = [
            self.dashboard_page,
            self.students_page,
            self.monitor_page,
            self.broadcast_page,
            self.announcement_page,
            self.files_page,
            self.analytics_page,
            self.ai_page,
            self.settings_page,
        ]

        for page in pages:
            self.stack.addWidget(page)

        content_layout.addWidget(self.stack)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

        self.activate_nav(0)

    # ========================================================
    # HELPER FUNCTIONS
    # ========================================================

    def page_header(self, title, subtitle):

        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 10)

        title_label = QLabel(title)
        title_label.setObjectName("pageTitle")

        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("pageSubTitle")

        layout.addWidget(title_label)
        layout.addWidget(subtitle_label)

        return widget

    def card(self, title, value):

        frame = QFrame()
        frame.setObjectName("card")

        layout = QVBoxLayout(frame)

        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")

        value_label = QLabel(value)
        value_label.setObjectName("cardValue")

        layout.addWidget(title_label)
        layout.addWidget(value_label)

        frame.value_label = value_label

        return frame

    def activate_nav(self, index):

        for i, button in enumerate(self.nav_buttons):

            if i == index:
                button.setObjectName(
                    "navButtonActive"
                )
            else:
                button.setObjectName(
                    "navButton"
                )

            button.style().unpolish(button)
            button.style().polish(button)

    def set_page(self, index, title):

        self.stack.setCurrentIndex(index)
        self.page_title.setText(title)
        self.activate_nav(index)

    # ========================================================
    # DASHBOARD
    # ========================================================

    def create_dashboard_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.setContentsMargins(0, 0, 0, 0)

        welcome = QLabel(
            "Welcome, Lab Instructor 👋"
        )
        welcome.setFont(
            QFont("Segoe UI", 17, QFont.Bold)
        )

        subtitle = QLabel(
            "Manage your computer laboratory from one centralized application."
        )
        subtitle.setObjectName("pageSubTitle")

        layout.addWidget(welcome)
        layout.addWidget(subtitle)
        layout.addSpacing(15)

        # Statistics

        stats = QHBoxLayout()

        self.total_card = self.card(
            "TOTAL STUDENTS",
            str(self.student_count)
        )

        self.active_card = self.card(
            "ACTIVE",
            str(self.active_count)
        )

        self.idle_card = self.card(
            "IDLE",
            str(self.idle_count)
        )

        self.offline_card = self.card(
            "OFFLINE",
            str(self.offline_count)
        )

        stats.addWidget(self.total_card)
        stats.addWidget(self.active_card)
        stats.addWidget(self.idle_card)
        stats.addWidget(self.offline_card)

        layout.addLayout(stats)
        layout.addSpacing(15)

        # Controls

        controls = QHBoxLayout()

        start = QPushButton("▶  Start Lab Session")
        start.setObjectName("success")
        start.clicked.connect(self.start_lab)

        end = QPushButton("■  End Session")
        end.setObjectName("danger")
        end.clicked.connect(self.end_lab)

        broadcast = QPushButton("📡  Broadcast Screen")
        broadcast.setObjectName("primary")
        broadcast.clicked.connect(self.show_broadcast)

        announce = QPushButton("📢  Send Announcement")
        announce.setObjectName("warn")
        announce.clicked.connect(
            self.show_announcements
        )

        controls.addWidget(start)
        controls.addWidget(end)
        controls.addWidget(broadcast)
        controls.addWidget(announce)
        controls.addStretch()

        layout.addLayout(controls)
        layout.addSpacing(15)

        # Monitoring table

        monitor_card = QFrame()
        monitor_card.setObjectName("card")

        monitor_layout = QVBoxLayout(
            monitor_card
        )

        heading = QLabel(
            "👨‍🎓  Live Student Monitoring"
        )

        heading.setFont(
            QFont("Segoe UI", 16, QFont.Bold)
        )

        monitor_layout.addWidget(heading)

        self.dashboard_table = self.create_student_table()

        monitor_layout.addWidget(
            self.dashboard_table
        )

        layout.addWidget(monitor_card)

        layout.addSpacing(15)

        # Student preview

        preview_card = QFrame()
        preview_card.setObjectName("card")

        preview_layout = QVBoxLayout(
            preview_card
        )

        preview_title = QLabel(
            "🧑‍💻  Student Application Preview"
        )

        preview_title.setFont(
            QFont("Segoe UI", 16, QFont.Bold)
        )

        preview_layout.addWidget(
            preview_title
        )

        row = QHBoxLayout()

        student_info = QLabel(
            "<b>Student:</b> Aarav Sharma<br>"
            "<b>ID:</b> STU001<br>"
            "<b>Status:</b> "
            "<font color='#16a34a'>● Connected</font><br>"
            "<b>Application:</b> VS Code<br>"
            "<b>Activity:</b> Writing Python code"
        )

        student_info.setStyleSheet(
            "background:#f8fafc;"
            "padding:15px;"
            "border-radius:8px;"
        )

        announcement = QLabel(
            "📢 <b>Teacher Announcement</b><br><br>"
            "Complete Practical 3 before "
            "the lab session ends."
        )

        announcement.setObjectName(
            "announcement"
        )

        row.addWidget(student_info)
        row.addWidget(announcement)

        preview_layout.addLayout(row)

        layout.addWidget(preview_card)

        return page

    # ========================================================
    # STUDENTS PAGE
    # ========================================================

    def create_students_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "Student Management",
                "View and manage all students connected to the laboratory."
            )
        )

        table = self.create_student_table()

        layout.addWidget(table)

        return page

    # ========================================================
    # STUDENT TABLE
    # ========================================================

    def create_student_table(self):

        table = QTableWidget()

        table.setColumnCount(5)

        table.setHorizontalHeaderLabels([
            "Student",
            "Student ID",
            "Status",
            "Application",
            "Current Activity"
        ])

        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )

        table.setAlternatingRowColors(True)

        return table

    def refresh_student_table(self):

        tables = []

        if hasattr(self, "dashboard_table"):
            tables.append(self.dashboard_table)

        if hasattr(self, "students_page"):
            pass

        for table in tables:

            table.setRowCount(
                len(self.students)
            )

            for row, student in enumerate(
                self.students
            ):

                for col, value in enumerate(
                    student
                ):

                    item = QTableWidgetItem(
                        value
                    )

                    if col == 2:

                        if value == "Active":
                            item.setText(
                                "🟢 Active"
                            )
                        elif value == "Idle":
                            item.setText(
                                "🟡 Idle"
                            )

                    table.setItem(
                        row,
                        col,
                        item
                    )

    # ========================================================
    # SCREEN MONITOR
    # ========================================================

    def create_monitor_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "Screen Monitoring",
                "Monitor student computers in real time."
            )
        )

        row = QHBoxLayout()

        screen = QLabel(
            "🖥\n\n"
            "STUDENT SCREEN PREVIEW\n\n"
            "Aarav Sharma • STU001\n\n"
            "VS Code\n"
            "Python practical in progress"
        )

        screen.setObjectName(
            "studentScreen"
        )

        screen.setAlignment(
            Qt.AlignCenter
        )

        screen.setMinimumHeight(400)

        controls = QVBoxLayout()

        selected = QLabel(
            "<b>Selected Student</b><br><br>"
            "Aarav Sharma<br>"
            "STU001<br><br>"
            "Status: 🟢 Active"
        )

        selected.setStyleSheet(
            "background:white;"
            "padding:20px;"
            "border-radius:10px;"
        )

        controls.addWidget(selected)

        lock = QPushButton(
            "🔒 Lock Student Screen"
        )

        lock.setObjectName("danger")

        lock.clicked.connect(
            lambda: QMessageBox.information(
                self,
                "Screen Lock",
                "Student screen lock command sent."
            )
        )

        unlock = QPushButton(
            "🔓 Unlock Student Screen"
        )

        unlock.setObjectName("success")

        unlock.clicked.connect(
            lambda: QMessageBox.information(
                self,
                "Screen Unlock",
                "Student screen unlocked."
            )
        )

        controls.addWidget(lock)
        controls.addWidget(unlock)
        controls.addStretch()

        row.addWidget(screen, 3)
        row.addLayout(controls, 1)

        layout.addLayout(row)

        return page

    # ========================================================
    # BROADCAST
    # ========================================================

    def create_broadcast_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "Screen Broadcast",
                "Share the teacher's screen with connected student computers."
            )
        )

        card = QFrame()
        card.setObjectName("card")

        card_layout = QVBoxLayout(card)

        preview = QLabel(
            "📡\n\n"
            "TEACHER SCREEN BROADCAST\n\n"
            "Preview Area"
        )

        preview.setObjectName(
            "studentScreen"
        )

        preview.setAlignment(
            Qt.AlignCenter
        )

        preview.setMinimumHeight(350)

        card_layout.addWidget(preview)

        controls = QHBoxLayout()

        start = QPushButton(
            "▶ Start Broadcast"
        )

        start.setObjectName("success")

        start.clicked.connect(
            lambda: QMessageBox.information(
                self,
                "Broadcast",
                "Teacher screen broadcast started."
            )
        )

        stop = QPushButton(
            "■ Stop Broadcast"
        )

        stop.setObjectName("danger")

        stop.clicked.connect(
            lambda: QMessageBox.information(
                self,
                "Broadcast",
                "Teacher screen broadcast stopped."
            )
        )

        controls.addWidget(start)
        controls.addWidget(stop)
        controls.addStretch()

        card_layout.addLayout(controls)

        layout.addWidget(card)

        return page

    # ========================================================
    # ANNOUNCEMENTS
    # ========================================================

    def create_announcement_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "Announcements",
                "Send important messages to students."
            )
        )

        card = QFrame()
        card.setObjectName("card")

        card_layout = QVBoxLayout(card)

        card_layout.addWidget(
            QLabel("Message")
        )

        self.message_box = QTextEdit()

        self.message_box.setPlaceholderText(
            "Type your announcement here..."
        )

        card_layout.addWidget(
            self.message_box
        )

        send = QPushButton(
            "📢 Send to All Students"
        )

        send.setObjectName("primary")

        send.clicked.connect(
            self.send_announcement
        )

        card_layout.addWidget(send)

        layout.addWidget(card)

        return page

    # ========================================================
    # FILE SHARING
    # ========================================================

    def create_files_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "File Sharing",
                "Distribute practical files and resources to students."
            )
        )

        card = QFrame()
        card.setObjectName("card")

        card_layout = QVBoxLayout(card)

        card_layout.addWidget(
            QLabel(
                "📁 Available Lab Files"
            )
        )

        files = [
            "Practical_03.pdf",
            "Dataset.csv",
            "Python_Reference.pdf",
            "Lab_Instructions.docx"
        ]

        for filename in files:

            row = QHBoxLayout()

            name = QLabel(
                "📄  " + filename
            )

            send = QPushButton(
                "Send"
            )

            send.setObjectName(
                "secondary"
            )

            send.clicked.connect(
                lambda checked=False,
                f=filename:
                self.file_sent(f)
            )

            row.addWidget(name)
            row.addStretch()
            row.addWidget(send)

            card_layout.addLayout(row)

        upload = QPushButton(
            "＋ Upload New File"
        )

        upload.setObjectName("primary")

        upload.clicked.connect(
            lambda: QMessageBox.information(
                self,
                "File Upload",
                "File selection module ready for integration."
            )
        )

        card_layout.addSpacing(10)
        card_layout.addWidget(upload)

        layout.addWidget(card)

        return page

    # ========================================================
    # ANALYTICS
    # ========================================================

    def create_analytics_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "Activity Analytics",
                "Understand student activity during the lab session."
            )
        )

        cards = QHBoxLayout()

        coding = self.card(
            "CODING TIME",
            "68%"
        )

        browsing = self.card(
            "REFERENCE BROWSING",
            "18%"
        )

        idle = self.card(
            "IDLE TIME",
            "9%"
        )

        distracting = self.card(
            "DISTRACTING SITES",
            "5%"
        )

        cards.addWidget(coding)
        cards.addWidget(browsing)
        cards.addWidget(idle)
        cards.addWidget(distracting)

        layout.addLayout(cards)

        layout.addSpacing(20)

        card = QFrame()
        card.setObjectName("card")

        card_layout = QVBoxLayout(card)

        title = QLabel(
            "Most Used Applications"
        )

        title.setFont(
            QFont("Segoe UI", 16, QFont.Bold)
        )

        card_layout.addWidget(title)

        applications = [
            ("VS Code", 82),
            ("Google Chrome", 56),
            ("GitHub", 43),
            ("PyCharm", 31),
            ("Command Prompt", 18)
        ]

        for name, value in applications:

            label = QLabel(
                f"{name}     {value}%"
            )

            progress = QProgressBar()

            progress.setValue(value)

            progress.setTextVisible(False)

            card_layout.addWidget(label)
            card_layout.addWidget(progress)

        layout.addWidget(card)

        return page

    # ========================================================
    # AI REPORT
    # ========================================================

    def create_ai_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "AI Activity Reports",
                "Generate human-readable summaries from student activity logs."
            )
        )

        card = QFrame()
        card.setObjectName("card")

        card_layout = QVBoxLayout(card)

        card_layout.addWidget(
            QLabel(
                "🤖 AI Generated Student Summary"
            )
        )

        report = QTextEdit()

        report.setReadOnly(True)

        report.setPlainText(
            "Student: Aarav Sharma\n"
            "Student ID: STU001\n\n"
            "Session Summary:\n\n"
            "The student spent most of the session "
            "working in VS Code on the Python practical. "
            "GitHub was used briefly for reference. "
            "The student remained active for approximately "
            "82% of the session and completed the assigned "
            "practical before the session ended.\n\n"
            "Attention Level: LOW\n"
            "Practical Completion: COMPLETED"
        )

        card_layout.addWidget(report)

        generate = QPushButton(
            "🤖 Generate AI Report"
        )

        generate.setObjectName("primary")

        generate.clicked.connect(
            self.generate_report
        )

        card_layout.addWidget(generate)

        layout.addWidget(card)

        return page

    # ========================================================
    # SETTINGS
    # ========================================================

    def create_settings_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        layout.addWidget(
            self.page_header(
                "System Settings",
                "Configure SmartLab server and laboratory settings."
            )
        )

        card = QFrame()
        card.setObjectName("card")

        card_layout = QVBoxLayout(card)

        server = QLineEdit(
            "192.168.1.100:8000"
        )

        card_layout.addWidget(
            QLabel("FastAPI Server Address")
        )

        card_layout.addWidget(server)

        mode = QComboBox()

        mode.addItems([
            "College LAN",
            "Localhost",
            "Development Mode"
        ])

        card_layout.addWidget(
            QLabel("Connection Mode")
        )

        card_layout.addWidget(mode)

        save = QPushButton(
            "Save Settings"
        )

        save.setObjectName("primary")

        save.clicked.connect(
            lambda: QMessageBox.information(
                self,
                "Settings",
                "Settings saved successfully."
            )
        )

        card_layout.addWidget(save)

        layout.addWidget(card)

        return page

    # ========================================================
    # NAVIGATION
    # ========================================================

    def show_dashboard(self):
        self.set_page(0, "Teacher Dashboard")

    def show_students(self):
        self.set_page(1, "Student Management")

    def show_monitor(self):
        self.set_page(2, "Screen Monitoring")

    def show_broadcast(self):
        self.set_page(3, "Screen Broadcast")

    def show_announcements(self):
        self.set_page(4, "Announcements")

    def show_files(self):
        self.set_page(5, "File Sharing")

    def show_analytics(self):
        self.set_page(6, "Activity Analytics")

    def show_ai_reports(self):
        self.set_page(7, "AI Activity Reports")

    def show_settings(self):
        self.set_page(8, "System Settings")

    # ========================================================
    # ACTIONS
    # ========================================================

    def start_lab(self):

        self.lab_running = True

        QMessageBox.information(
            self,
            "Lab Session",
            "Lab session started successfully."
        )

    def end_lab(self):

        self.lab_running = False

        QMessageBox.information(
            self,
            "Lab Session",
            "Lab session ended."
        )

    def send_announcement(self):

        message = self.message_box.toPlainText().strip()

        if not message:

            QMessageBox.warning(
                self,
                "Announcement",
                "Please enter a message first."
            )

            return

        QMessageBox.information(
            self,
            "Announcement Sent",
            "Announcement sent to all connected students."
        )

        self.message_box.clear()

    def file_sent(self, filename):

        QMessageBox.information(
            self,
            "File Sharing",
            f"{filename} sent to connected students."
        )

    def generate_report(self):

        QMessageBox.information(
            self,
            "AI Report",
            "AI activity report generated successfully."
        )

    # ========================================================
    # DEMO ACTIVITY
    # ========================================================

    def simulate_activity(self):

        if not self.lab_running:
            return

        index = random.randint(
            0,
            len(self.students) - 1
        )

        student = self.students[index]

        apps = [
            "VS Code",
            "Chrome",
            "GitHub",
            "PyCharm"
        ]

        activities = [
            "Writing code",
            "Reading documentation",
            "Running practical",
            "Debugging program",
            "Reference search"
        ]

        if student[2] == "Active":

            student[3] = random.choice(apps)
            student[4] = random.choice(activities)

        self.refresh_student_table()

    def update_clock(self):

        now = datetime.now().strftime(
            "%d %b %Y  •  %I:%M:%S %p"
        )

        self.clock_label.setText(
            "🟢 LAN Connected     " + now
        )


# ============================================================
# APPLICATION START
# ============================================================

def main():

    app = QApplication(sys.argv)

    window = SmartLabApp()

    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()