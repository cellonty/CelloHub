from __future__ import annotations

from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QProgressBar,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from config import COLORS
from i18n import tr


class DownloadDialog(QDialog):
    def __init__(self, map_name: str, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowTitle(tr("dialog.download.title"))
        self.setMinimumWidth(420)
        self.setStyleSheet(f"background-color: {COLORS['bg_main']}; color: {COLORS['text_primary']};")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        title = QLabel(map_name)
        title.setWordWrap(True)
        title.setStyleSheet(f"color: {COLORS['text_primary']}; font-size: 14px; font-weight: 600;")
        layout.addWidget(title)

        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(6)
        layout.addWidget(self.progress)

        self.status = QLabel(tr("dialog.download.preparing"))
        self.status.setStyleSheet(f"color: {COLORS['text_secondary']}; font-size: 11px;")
        layout.addWidget(self.status)

        buttons = QHBoxLayout()
        buttons.addStretch()
        close_btn = QPushButton(tr("dialog.hide"))
        close_btn.clicked.connect(self.hide)
        buttons.addWidget(close_btn)
        layout.addLayout(buttons)

    def update_progress(self, value: float, status: str) -> None:
        self.progress.setValue(int(max(0, min(100, value))))
        labels = {
            "downloading": tr("dialog.download.downloading"),
            "extracting": tr("dialog.download.extracting"),
            "completed": tr("dialog.download.completed"),
            "error": tr("dialog.download.error"),
        }
        self.status.setText(labels.get(status, status))


class InfoDialog(QDialog):
    def __init__(self, map_data: dict, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowTitle(str(map_data.get("name") or ""))
        self.setMinimumWidth(480)
        self.setStyleSheet(f"background-color: {COLORS['bg_main']}; color: {COLORS['text_primary']};")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(12)

        title = QLabel(str(map_data.get("name") or ""))
        title.setWordWrap(True)
        title.setStyleSheet(f"color: {COLORS['text_primary']}; font-size: 16px; font-weight: 700;")
        layout.addWidget(title)

        details = QLabel(
            f"{tr('details.author')} {map_data.get('author') or 'Unknown'}\n"
            f"ID: {map_data.get('id') or '-'}\n"
            f"{tr('details.ratings', count=int(float(map_data.get('rating') or 0)))}"
        )
        details.setStyleSheet(f"color: {COLORS['text_secondary']}; font-size: 12px;")
        layout.addWidget(details)

        description = str(map_data.get("description") or "").strip()
        if description:
            body = QLabel(description)
            body.setWordWrap(True)
            body.setStyleSheet(f"color: {COLORS['text_secondary']}; font-size: 12px;")
            layout.addWidget(body)

        layout.addStretch()
        buttons = QHBoxLayout()
        buttons.addStretch()
        close_btn = QPushButton(tr("dialog.close"))
        close_btn.clicked.connect(self.accept)
        buttons.addWidget(close_btn)
        layout.addLayout(buttons)
