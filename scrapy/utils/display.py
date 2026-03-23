"""
pprint and pformat wrappers with colorization support
"""
import ctypes
import platform
import sys
from pprint import pformat as pformat_
from typing import Any
from packaging.version import Version as parse_version

def _enable_windows_terminal_processing() -> bool:
    pass

def _tty_supports_color() -> bool:
    pass

def _colorize(text: str, colorize: bool=True) -> str:
    pass

def pformat(obj: Any, *args: Any, **kwargs: Any) -> str:
    pass

def pprint(obj: Any, *args: Any, **kwargs: Any) -> None:
    pass