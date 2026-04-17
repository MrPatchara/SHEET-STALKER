import os
import re
import sys
from io import BytesIO
from typing import Dict, Optional, Tuple

import pandas as pd
import requests
from PyQt6.QtCore import QObject, QThread, Qt, pyqtSignal
from PyQt6.QtGui import QIcon, QMovie
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QGridLayout,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


SHEET_ID_PATTERN = re.compile(r"/spreadsheets/d/([a-zA-Z0-9-_]+)")
LOGIN_USERNAME = "root"
LOGIN_PASSWORD = "Anas@5911"
APP_ICON_PATH = os.path.join(os.path.dirname(__file__), "icon.ico")


class LoginDialog(QDialog):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("SHEET STALKER // ROOT GATE")
        self.setWindowIcon(QIcon(APP_ICON_PATH))
        self.setFixedSize(450, 320)
        self.setModal(True)

        self._build_ui()
        self._apply_theme()
        self._start_gif_animation()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(18, 18, 18, 18)
        root.setSpacing(12)

        art_card = QFrame()
        art_layout = QVBoxLayout(art_card)
        art_layout.setContentsMargins(0, 0, 0, 0)
        art_layout.setSpacing(0)

        self.art_label = QLabel()
        self.art_label.setObjectName("artPreview")
        self.art_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.art_label.setMinimumHeight(90)
        art_layout.addWidget(self.art_label)
        root.addWidget(art_card)

        header = QFrame()
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(4)

        title = QLabel("WARNING!")
        title.setObjectName("loginTitle")
        subtitle = QLabel("This tool is for [<span style='color: #ff4d5a;'> HACKING </span>] only, do not use it for legal purposes.")
        subtitle.setObjectName("loginSubTitle")
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        root.addWidget(header)

        form = QGridLayout()
        form.setHorizontalSpacing(10)
        form.setVerticalSpacing(10)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Devil's name")
        self.username_input.setMinimumHeight(40)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Secret code")
        self.password_input.setMinimumHeight(40)
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)

        form.addWidget(QLabel("DEVIL'S"), 0, 0)
        form.addWidget(self.username_input, 0, 1)
        form.addWidget(QLabel("CODE"), 1, 0)
        form.addWidget(self.password_input, 1, 1)
        root.addLayout(form)

        buttons = QHBoxLayout()
        buttons.addStretch()

        self.login_btn = QPushButton("LOGIN")
        self.login_btn.clicked.connect(self.on_login_clicked)
        buttons.addWidget(self.login_btn)

        root.addLayout(buttons)

        self.message_label = QLabel("Enter credentials to continue.")
        self.message_label.setObjectName("loginMessage")
        root.addWidget(self.message_label)

        self.password_input.returnPressed.connect(self.on_login_clicked)

    def _start_gif_animation(self) -> None:
        gif_path = os.path.join(os.path.dirname(__file__), "pic001.gif")
        self._gif_movie = QMovie(gif_path)

        if self._gif_movie.isValid():
            self.art_label.setMovie(self._gif_movie)
            self._gif_movie.start()
            return

        self.art_label.setText("[ missing pic001.gif ]")

    def _apply_theme(self) -> None:
        self.setStyleSheet(
            """
            QDialog {
                background-color: #090608;
                color: #ffd5d8;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
            }
            QFrame {
                background: transparent;
            }
            QLabel#artPreview {
                color: #ff5f6d;
                font-size: 12px;
                line-height: 1.1;
                letter-spacing: 1px;
            }
            QLabel#loginTitle {
                color: #ff4d5a;
                font-size: 26px;
                font-weight: bold;
                letter-spacing: 2px;
            }
            QLabel#loginSubTitle {
                color: #ff9ba4;
                font-size: 12px;
            }
            QLabel {
                color: #ffb7bf;
                font-weight: bold;
            }
            QLabel#loginMessage {
                color: #ff808c;
                font-weight: normal;
            }
            QLineEdit {
                background-color: #13070a;
                border: 1px solid #7e1a26;
                border-radius: 8px;
                padding: 10px 10px;
                color: #ffe9ec;
                font-size: 14px;
                selection-background-color: #8e1f2c;
            }
            QPushButton {
                background-color: #8e1f2c;
                border: 1px solid #bf3a4b;
                color: #ffffff;
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #b02d3d;
            }
            QPushButton:pressed {
                background-color: #701824;
            }
            """
        )

    def on_login_clicked(self) -> None:
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if username == LOGIN_USERNAME and password == LOGIN_PASSWORD:
            self.accept()
            return

        self.message_label.setText("Access denied. Invalid username or password.")
        self.password_input.clear()
        self.password_input.setFocus()


class GoogleSheetService:
    @staticmethod
    def extract_sheet_id(value: str) -> str:
        value = value.strip()
        if not value:
            return ""

        match = SHEET_ID_PATTERN.search(value)
        if match:
            return match.group(1)

        return value

    @staticmethod
    def check_sheet_access(sheet_id: str) -> Tuple[str, Optional[bytes], str]:
        url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx"

        try:
            response = requests.get(url, timeout=20, allow_redirects=True)
        except requests.RequestException as exc:
            return "error", None, f"Network error: {exc}"

        final_url = response.url.lower()
        is_text = "text" in response.headers.get("Content-Type", "").lower()
        body_preview = response.text[:500].lower() if is_text else ""

        if response.status_code == 404:
            return "not_found", None, "Sheet not found (404)."

        if "servicelogin" in final_url or "accounts.google.com" in final_url:
            return "restricted", None, "Access denied (login required or private sheet)."

        if "requested entity was not found" in body_preview:
            return "not_found", None, "Sheet ID is invalid or removed."

        if response.status_code != 200:
            return "error", None, f"Unexpected HTTP status: {response.status_code}"

        content_type = response.headers.get("Content-Type", "").lower()
        is_excel_like = (
            "spreadsheetml" in content_type
            or "application/octet-stream" in content_type
            or response.content[:2] == b"PK"
        )

        if not is_excel_like:
            return "restricted", None, "Sheet is not publicly downloadable."

        return "public", response.content, "Public with link: access OK."

    @staticmethod
    def parse_all_tabs(xlsx_content: bytes) -> Dict[str, pd.DataFrame]:
        return pd.read_excel(BytesIO(xlsx_content), sheet_name=None, engine="openpyxl")

    @staticmethod
    def parse_filter_tokens(raw_filter: str) -> list[str]:
        return [token.strip().lower() for token in raw_filter.split(",") if token.strip()]

    @staticmethod
    def filter_tabs(tabs: Dict[str, pd.DataFrame], raw_filter: str) -> Dict[str, pd.DataFrame]:
        tokens = GoogleSheetService.parse_filter_tokens(raw_filter)
        if not tokens:
            return tabs

        filtered: Dict[str, pd.DataFrame] = {}
        for sheet_name, df in tabs.items():
            if any(token in sheet_name.lower() for token in tokens):
                filtered[sheet_name] = df

        return filtered

    @staticmethod
    def build_safe_excel_sheet_name(raw_name: str, used_names: set[str]) -> str:
        clean = re.sub(r"[\\/*?:\[\]]+", "_", raw_name).strip()
        base = (clean or "Sheet")[:31]

        if base not in used_names:
            used_names.add(base)
            return base

        index = 2
        while True:
            suffix = f"_{index}"
            candidate = (base[: 31 - len(suffix)] + suffix)[:31]
            if candidate not in used_names:
                used_names.add(candidate)
                return candidate
            index += 1

    @staticmethod
    def build_safe_file_stem(raw_name: str, used_names: set[str]) -> str:
        stem = re.sub(r"[^a-zA-Z0-9_-]+", "_", raw_name).strip("_") or "sheet"
        if stem not in used_names:
            used_names.add(stem)
            return stem

        index = 2
        while True:
            candidate = f"{stem}_{index}"
            if candidate not in used_names:
                used_names.add(candidate)
                return candidate
            index += 1


class FetchWorker(QObject):
    finished = pyqtSignal(str, str, object)

    def __init__(self, sheet_id: str, raw_filter: str) -> None:
        super().__init__()
        self.sheet_id = sheet_id
        self.raw_filter = raw_filter

    def run(self) -> None:
        status, content, detail = GoogleSheetService.check_sheet_access(self.sheet_id)

        if status != "public" or content is None:
            self.finished.emit(status, detail, None)
            return

        try:
            tabs = GoogleSheetService.parse_all_tabs(content)
            filtered_tabs = GoogleSheetService.filter_tabs(tabs, self.raw_filter)
        except Exception as exc:
            self.finished.emit("error", f"Could not parse workbook: {exc}", None)
            return

        if not filtered_tabs:
            self.finished.emit(
                "no_match",
                "Loaded workbook but no tab name matched the filter.",
                None,
            )
            return

        self.finished.emit("public", detail, filtered_tabs)


class GoogleSheetToolWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("SHEET STALKER - Google Sheet H4CK1NG Tool")
        self.setWindowIcon(QIcon(APP_ICON_PATH))
        self.resize(780, 520)
        self.setMinimumSize(720, 460)

        self.dataframes: Optional[Dict[str, pd.DataFrame]] = None
        self.thread: Optional[QThread] = None
        self.worker: Optional[FetchWorker] = None
        self.top_deco_movie: Optional[QMovie] = None

        self._build_ui()
        self._apply_theme()
        self._start_top_deco_animation()

    def _build_ui(self) -> None:
        root = QWidget()
        self.setCentralWidget(root)

        layout = QVBoxLayout(root)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        top_card = QFrame()
        top_card.setObjectName("topCard")
        top_layout = QVBoxLayout(top_card)
        top_layout.setContentsMargins(16, 16, 16, 16)
        top_layout.setSpacing(8)

        header_row = QHBoxLayout()
        header_row.setSpacing(10)

        text_col = QVBoxLayout()
        text_col.setContentsMargins(0, 0, 0, 0)
        text_col.setSpacing(4)

        title = QLabel("SHEET STALKER - P4TCH4R4.A")
        title.setObjectName("headline")
        subtitle = QLabel("Google Sheet Anonymous Access Checker & Downloader")
        subtitle.setObjectName("subline")
        text_col.addWidget(title)
        text_col.addWidget(subtitle)

        self.top_deco_label = QLabel()
        self.top_deco_label.setObjectName("topDecoGif")
        self.top_deco_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.top_deco_label.setFixedSize(210, 130)

        header_row.addLayout(text_col, 1)
        header_row.addWidget(self.top_deco_label, 0, Qt.AlignmentFlag.AlignTop)
        top_layout.addLayout(header_row)

        self.sheet_input = QLineEdit()
        self.sheet_input.setPlaceholderText("Paste Google Sheet ID or full URL")
        top_layout.addWidget(QLabel("Target Sheet ID / URL"))
        top_layout.addWidget(self.sheet_input)

        actions = QHBoxLayout()
        actions.setSpacing(8)

        self.fetch_btn = QPushButton("Check Access + Fetch")
        self.fetch_btn.clicked.connect(self.on_fetch_clicked)
        actions.addWidget(self.fetch_btn)

        self.save_btn = QPushButton("Export CSV (multi file)")
        self.save_btn.setEnabled(False)
        self.save_btn.clicked.connect(self.on_save_clicked)
        actions.addWidget(self.save_btn)

        self.export_excel_btn = QPushButton("Export XLSX (single file)")
        self.export_excel_btn.setEnabled(False)
        self.export_excel_btn.clicked.connect(self.on_export_excel_clicked)
        actions.addWidget(self.export_excel_btn)

        actions.addStretch()
        top_layout.addLayout(actions)
        layout.addWidget(top_card)

        self.status_label = QLabel("Status: Ready")
        self.status_label.setObjectName("statusLine")
        layout.addWidget(self.status_label)

        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        self.result_text.setObjectName("resultPane")
        layout.addWidget(self.result_text, 1)

        self._set_result(
            "Access states:\n"
            "- public: anyone with link can download xlsx.\n"
            "- restricted: login/private/not downloadable.\n"
            "- not_found: wrong or deleted sheet ID.\n"
            "- no_match: filter does not match any tab.\n\n"
            "Tip: leave filter empty to load every tab."
        )

    def _start_top_deco_animation(self) -> None:
        gif_path = os.path.join(os.path.dirname(__file__), "01.gif")
        self.top_deco_movie = QMovie(gif_path)

        if self.top_deco_movie.isValid():
            self.top_deco_movie.setScaledSize(self.top_deco_label.size())
            self.top_deco_label.setMovie(self.top_deco_movie)
            self.top_deco_movie.start()
            return

        self.top_deco_label.setText("01.gif missing")

    def _apply_theme(self) -> None:
        self.setStyleSheet(
            """
            QWidget {
                background-color: #0f1114;
                color: #e8ebef;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 13px;
            }
            QFrame#topCard {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1a1114, stop:1 #120b0f);
                border: 1px solid #6a1b22;
                border-radius: 10px;
            }
            QLabel#headline {
                color: #ff4d5a;
                font-size: 28px;
                font-weight: bold;
                letter-spacing: 2px;
            }
            QLabel#subline {
                color: #f8a5ad;
                font-size: 13px;
            }
            QLabel#topDecoGif {
                background: transparent;
                border: none;
                color: #ff9ba4;
                font-size: 11px;
            }
            QLabel#statusLine {
                color: #ff7983;
                font-weight: bold;
            }
            QLineEdit, QTextEdit {
                background-color: #161a20;
                border: 1px solid #3b1c20;
                border-radius: 8px;
                padding: 8px;
                color: #f2f4f8;
                selection-background-color: #8e1f2c;
            }
            QPushButton {
                background-color: #8e1f2c;
                border: 1px solid #bf3a4b;
                color: #ffffff;
                border-radius: 8px;
                padding: 8px 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #b02d3d;
            }
            QPushButton:pressed {
                background-color: #701824;
            }
            QPushButton:disabled {
                background-color: #3d2629;
                border: 1px solid #4a3437;
                color: #9a8f91;
            }
            QTextEdit#resultPane {
                border: 1px solid #4a1d25;
                border-radius: 10px;
                background-color: #11161c;
            }
            """
        )

    def _set_result(self, text: str) -> None:
        self.result_text.setPlainText(text)

    def _set_busy(self, busy: bool) -> None:
        self.fetch_btn.setEnabled(not busy)
        if busy:
            self.save_btn.setEnabled(False)
            self.export_excel_btn.setEnabled(False)

    def on_fetch_clicked(self) -> None:
        sheet_id = GoogleSheetService.extract_sheet_id(self.sheet_input.text())
        if not sheet_id:
            QMessageBox.warning(self, "Missing input", "Please enter a Google Sheet ID or URL.")
            return

        self._set_busy(True)
        self.status_label.setText("Status: Checking access...")
        self._set_result("Working...")

        self.thread = QThread()
        self.worker = FetchWorker(sheet_id=sheet_id, raw_filter="")
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_fetch_finished)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def on_fetch_finished(self, status: str, detail: str, tabs: object) -> None:
        self._set_busy(False)

        if status != "public" or tabs is None:
            self.dataframes = None
            self.save_btn.setEnabled(False)
            self.export_excel_btn.setEnabled(False)
            self.status_label.setText(f"Status: {status}")
            self._set_result(
                "Access check result:\n"
                f"- Status: {status}\n"
                f"- Detail: {detail}\n\n"
                "Expected for success: sheet must be viewable by anyone with link."
            )
            return

        self.dataframes = tabs
        self.save_btn.setEnabled(True)
        self.export_excel_btn.setEnabled(True)
        self.status_label.setText("Status: public and loaded")

        lines = [
            "Access check result:",
            f"- Status: public",
            f"- Detail: {detail}",
            "",
            "Loaded tabs:",
        ]
        for name, df in self.dataframes.items():
            lines.append(f"- {name}: {len(df)} rows x {len(df.columns)} cols")

        self._set_result("\n".join(lines))

    def on_save_clicked(self) -> None:
        if not self.dataframes:
            QMessageBox.information(self, "No data", "No tabs loaded yet.")
            return

        target_dir = QFileDialog.getExistingDirectory(self, "Choose output folder")
        if not target_dir:
            return

        saved = 0
        errors: list[str] = []
        used_names: set[str] = set()

        for sheet_name, df in self.dataframes.items():
            safe_name = GoogleSheetService.build_safe_file_stem(sheet_name, used_names)
            path = os.path.join(target_dir, f"{safe_name}.csv")
            try:
                df.to_csv(path, index=False, encoding="utf-8-sig")
                saved += 1
            except Exception as exc:
                errors.append(f"{sheet_name}: {exc}")

        if errors:
            self.status_label.setText(f"Status: Saved {saved} tab(s), some errors")
            self._set_result("Save completed with errors:\n" + "\n".join(errors))
            return

        self.status_label.setText(f"Status: Saved {saved} tab(s) successfully")
        self._set_result(f"Saved {saved} tab(s) to:\n{target_dir}")

    def on_export_excel_clicked(self) -> None:
        if not self.dataframes:
            QMessageBox.information(self, "No data", "No tabs loaded yet.")
            return

        save_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save as single Excel file",
            "",
            "Excel file (*.xlsx)",
        )
        if not save_path:
            return

        try:
            with pd.ExcelWriter(save_path, engine="openpyxl") as writer:
                used_names: set[str] = set()
                for sheet_name, df in self.dataframes.items():
                    safe_sheet_name = GoogleSheetService.build_safe_excel_sheet_name(sheet_name, used_names)
                    df.to_excel(writer, sheet_name=safe_sheet_name, index=False)
        except Exception as exc:
            self.status_label.setText("Status: Export Excel failed")
            self._set_result(f"Excel export failed:\n{exc}")
            return

        self.status_label.setText(f"Status: Exported {len(self.dataframes)} tab(s) to Excel")
        self._set_result(
            "Single Excel export completed:\n"
            f"- File: {save_path}\n"
            f"- Tabs: {len(self.dataframes)}"
        )


def main() -> None:
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(APP_ICON_PATH))
    login = LoginDialog()

    if login.exec() != QDialog.DialogCode.Accepted:
        return

    window = GoogleSheetToolWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
