from dataclasses import dataclass
import os
import sys
from pathlib import Path


def resource_path(*parts: str) -> Path:
    base = getattr(sys, "_MEIPASS", None)
    if base:
        return Path(base).joinpath(*parts)
    return Path(__file__).resolve().parent.joinpath(*parts)

APP_NAME = "CellHub"
APP_DATA = Path(os.environ.get("APPDATA", Path.home())) / APP_NAME
MAPS_DIR = APP_DATA / "maps"
BACKUP_DIR = APP_DATA / "backups"
for directory in (APP_DATA, MAPS_DIR, BACKUP_DIR):
    directory.mkdir(parents=True, exist_ok=True)

DEFAULT_MAP_FILE = "Labs_Underpass_P.upk"

COLORS = {
    "bg_main": "#121212",
    "bg_sidebar": "#18181C",
    "bg_card": "#202024",
    "bg_hover": "#2A2A30",
    "accent": "#0074E4",
    "accent_hover": "#0086FF",
    "text_primary": "#F5F5F5",
    "text_secondary": "#9A9A9E",
    "success": "#00C853",
    "warning": "#FFA500",
    "error": "#FF5252",
}
CARD_WIDTH = 280
CARD_HEIGHT = 158


@dataclass
class DownloadProgress:
    item_id: str
    name: str
    progress: float = 0.0
    status: str = "queued"
    error: str | None = None
