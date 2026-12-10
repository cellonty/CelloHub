from __future__ import annotations

import asyncio
import logging
import time
from collections.abc import Awaitable, Callable

import psutil

logger = logging.getLogger(__name__)


class ProcessMonitor:
    PROCESS_NAME = "RocketLeague.exe"

    def __init__(self, on_process_exit: Callable[[], Awaitable[None]] | None = None):
        self.on_process_exit = on_process_exit
        self.monitoring = False

    def is_rocket_league_running(self) -> bool:
        for process in psutil.process_iter(["name"]):
            try:
                if (process.info.get("name") or "").lower() == self.PROCESS_NAME.lower():
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return False

    def get_rocket_league_process(self) -> psutil.Process | None:
        for process in psutil.process_iter(["name"]):
            try:
                if (process.info.get("name") or "").lower() == self.PROCESS_NAME.lower():
                    return process
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return None

    async def wait_for_process_start(self, timeout: int = 120) -> bool:
        started = time.monotonic()
        while time.monotonic() - started < timeout:
            if self.get_rocket_league_process() is not None:
                return True
            await asyncio.sleep(1)
        return False

    async def wait_for_game(self, start_timeout: int = 120, exit_timeout: int | None = None) -> bool:
        if self.get_rocket_league_process() is None:
            if not await self.wait_for_process_start(start_timeout):
                return False
        return await self.wait_for_process_exit(exit_timeout)

    async def wait_for_process_exit(self, timeout: int | None = None) -> bool:
        process = self.get_rocket_league_process()
        if process is None:
            return False
        self.monitoring = True
        started = time.monotonic()
        try:
            while self.monitoring and psutil.pid_exists(process.pid):
                if timeout is not None and time.monotonic() - started >= timeout:
                    return False
                await asyncio.sleep(1)
            if self.on_process_exit:
                await self.on_process_exit()
            return True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return True
        finally:
            self.monitoring = False

    def start_monitoring(self) -> None:
        self.monitoring = True

    def stop_monitoring(self) -> None:
        self.monitoring = False
