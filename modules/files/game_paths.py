from __future__ import annotations

import json
import logging
import subprocess
from pathlib import Path

from i18n import tr

logger = logging.getLogger(__name__)


class GamePathFinder:
    @staticmethod
    def find_epic_games_path() -> Path | None:
        manifests_candidates = [
            Path(r"C:\ProgramData\Epic\EpicGamesLauncher\Data\Manifests"),
            Path.home() / "AppData/Local/EpicGamesLauncher/Saved/Data/Manifests",
        ]
        for manifests_dir in manifests_candidates:
            found = GamePathFinder.find_in_manifests(manifests_dir)
            if found:
                return found
        for candidate in (
            Path(r"C:\Program Files\Epic Games\rocketleague"),
            Path(r"C:\Program Files\Epic Games\RocketLeague"),
            Path(r"D:\Program Files\Epic Games\RocketLeague"),
        ):
            if GamePathFinder.validate_game_path(candidate):
                return candidate
        return None

    @staticmethod
    def find_in_manifests(manifests_dir: Path) -> Path | None:
        if not manifests_dir.exists():
            return None
        for manifest_file in manifests_dir.glob("*.item"):
            try:
                data = json.loads(manifest_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            app_name = str(data.get("AppName", "")).lower()
            display_name = str(data.get("DisplayName", "")).lower()
            if "rocket" not in app_name and "rocket" not in display_name:
                continue
            location = data.get("InstallLocation")
            candidate = Path(location) if location else None
            if candidate and candidate.exists():
                return candidate
        return None

    @staticmethod
    def validate_game_path(game_path: Path | str | None) -> bool:
        if not game_path:
            return False
        root = Path(game_path)
        if (root / "TAGame" / "CookedPCConsole").exists():
            return True
        return (root / "Binaries" / "Win64" / "RocketLeague.exe").exists()

    @staticmethod
    def find_original_map_file(game_path: Path | str) -> Path | None:
        target = Path(game_path) / "TAGame" / "CookedPCConsole" / "Labs_Underpass_P.upk"
        return target if target.exists() else None

    @staticmethod
    def find_launcher(game_path: Path | str) -> Path | None:
        binaries = Path(game_path) / "Binaries" / "Win64"
        for name in ("RocketLeague.exe", "RocketLeague_EAC.exe", "Launcher.exe"):
            candidate = binaries / name
            if candidate.exists():
                return candidate
        return None

    @staticmethod
    def launch_game(game_path: Path | str) -> tuple[bool, str]:
        launcher = GamePathFinder.find_launcher(game_path)
        if launcher is None:
            return False, tr("error.launcher_missing")
        try:
            subprocess.Popen([str(launcher)], cwd=str(launcher.parent), close_fds=True)
            return True, launcher.name
        except OSError as exc:
            return False, tr("error.launch_failed", error=exc)
