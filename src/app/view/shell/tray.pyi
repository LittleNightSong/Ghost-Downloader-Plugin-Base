from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QProxyStyle, QSystemTrayIcon
from _typeshed import Incomplete
from enum import Enum
from qfluentwidgets import FluentIconBase, RoundMenu

class GhostIcon(FluentIconBase, Enum):
    GHOST = 'ghost'
    def path(self, theme=...) -> str: ...
    def icon(self, theme=..., color=None) -> QIcon: ...
    def render(self, painter, rect, theme=..., indexes=None, **attributes) -> None: ...

class MenuStyle(QProxyStyle):
    def __init__(self, iconSize: int = 14) -> None: ...
    def pixelMetric(self, metric, option, widget): ...
    def polish(self, app, /) -> None: ...
    def unpolish(self, app, /) -> None: ...

class AcrylicMenu(RoundMenu):
    isSubMenu: bool
    parentMenu: Incomplete
    menuItem: Incomplete
    lastHoverItem: Incomplete
    lastHoverSubMenuItem: Incomplete
    isHideBySystem: bool
    itemHeight: int
    hBoxLayout: Incomplete
    view: Incomplete
    windowEffect: Incomplete
    aniManager: Incomplete
    timer: Incomplete
    def __init__(self, title: str = '', parent=None) -> None: ...
    def adjustPosition(self) -> None: ...
    def showEvent(self, event): ...
    def paintEvent(self, e) -> None: ...

class TrayRoundMenu(RoundMenu):
    def showEvent(self, event) -> None: ...

TrayMenu: Incomplete

class SystemTrayIcon(QSystemTrayIcon):
    NAME: str
    def __init__(self, taskService, speedMeter, icon: QIcon, parent=None) -> None: ...
