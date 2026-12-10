from config import COLORS

STYLES = f"""
/* Main Window */
QMainWindow {{
    background-color: {COLORS['bg_main']};
}}

/* Central Widget */
QWidget {{
    background-color: {COLORS['bg_main']};
    color: {COLORS['text_primary']};
}}

/* Sidebar */
#sidebar {{
    background-color: {COLORS['bg_sidebar']};
    border-right: 1px solid {COLORS['bg_card']};
}}

/* Top Bar */
#topbar {{
    background-color: {COLORS['bg_sidebar']};
    border-bottom: 1px solid {COLORS['bg_card']};
}}

/* Buttons */
QPushButton {{
    background-color: {COLORS['accent']};
    color: {COLORS['text_primary']};
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
}}

QPushButton:hover {{
    background-color: {COLORS['accent_hover']};
}}

QPushButton:pressed {{
    background-color: {COLORS['accent']};
    opacity: 0.8;
}}

/* Secondary Button */
QPushButton#secondaryBtn {{
    background-color: {COLORS['bg_card']};
    color: {COLORS['text_primary']};
}}

QPushButton#secondaryBtn:hover {{
    background-color: {COLORS['bg_hover']};
}}

/* Search Input */
QLineEdit {{
    background-color: {COLORS['bg_card']};
    color: {COLORS['text_primary']};
    border: 1px solid {COLORS['bg_card']};
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 13px;
}}

QLineEdit:focus {{
    border: 1px solid {COLORS['accent']};
}}

QLineEdit::placeholder {{
    color: {COLORS['text_secondary']};
}}

/* ComboBox */
QComboBox {{
    background-color: {COLORS['bg_card']};
    color: {COLORS['text_primary']};
    border: 1px solid {COLORS['bg_card']};
    border-radius: 6px;
    padding: 6px 12px;
    font-size: 13px;
}}

QComboBox:hover {{
    background-color: {COLORS['bg_hover']};
}}

QComboBox::drop-down {{
    border: none;
    background: none;
}}

QComboBox::down-arrow {{
    image: none;
    width: 10px;
}}

QComboBox QAbstractItemView {{
    background-color: {COLORS['bg_card']};
    color: {COLORS['text_primary']};
    border: 1px solid {COLORS['bg_card']};
    selection-background-color: {COLORS['accent']};
}}

/* ScrollBar */
QScrollBar:vertical {{
    background-color: {COLORS['bg_main']};
    width: 12px;
    border-radius: 6px;
}}

QScrollBar::handle:vertical {{
    background-color: {COLORS['bg_card']};
    border-radius: 6px;
}}

QScrollBar::handle:vertical:hover {{
    background-color: {COLORS['bg_hover']};
}}

QScrollBar:horizontal {{
    background-color: {COLORS['bg_main']};
    height: 12px;
    border-radius: 6px;
}}

QScrollBar::handle:horizontal {{
    background-color: {COLORS['bg_card']};
    border-radius: 6px;
}}

QScrollBar::handle:horizontal:hover {{
    background-color: {COLORS['bg_hover']};
}}

/* Labels */
QLabel {{
    color: {COLORS['text_primary']};
}}

QLabel#secondaryLabel {{
    color: {COLORS['text_secondary']};
}}

/* Frame */
QFrame {{
    background-color: {COLORS['bg_main']};
    border: none;
}}

/* Tabs */
QTabWidget::pane {{
    border: none;
    background-color: {COLORS['bg_main']};
}}

QTabBar::tab {{
    background-color: {COLORS['bg_sidebar']};
    color: {COLORS['text_secondary']};
    padding: 8px 16px;
    border: none;
    margin: 0px;
}}

QTabBar::tab:selected {{
    background-color: {COLORS['bg_main']};
    color: {COLORS['text_primary']};
    border-bottom: 3px solid {COLORS['accent']};
}}

QTabBar::tab:hover {{
    background-color: {COLORS['bg_hover']};
}}

/* Progress Bar */
QProgressBar {{
    background-color: {COLORS['bg_card']};
    border: none;
    border-radius: 4px;
    height: 4px;
}}

QProgressBar::chunk {{
    background-color: {COLORS['accent']};
    border-radius: 4px;
}}

/* Dialogs */
QDialog {{
    background-color: {COLORS['bg_main']};
}}

/* StatusBar */
QStatusBar {{
    background-color: {COLORS['bg_sidebar']};
    color: {COLORS['text_primary']};
    border-top: 1px solid {COLORS['bg_card']};
}}

/* Message Box */
QMessageBox {{
    background-color: {COLORS['bg_main']};
}}

QMessageBox QLabel {{
    color: {COLORS['text_primary']};
}}

QMessageBox QPushButton {{
    min-width: 60px;
}}
"""
