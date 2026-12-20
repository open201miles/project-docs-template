from __future__ import annotations

from pathlib import Path
from typing import Any


def pytest_configure(config: Any) -> None:
    """Anchor pytest basetemp to repo root when caller has not provided --basetemp."""
    if getattr(config.option, "basetemp", None) is None:
        root = Path(str(config.rootpath))
        config.option.basetemp = str(root / ".pytest_temp")
