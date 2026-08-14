from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from qfluentwidgets import TransparentToolButton

class TrackButton(TransparentToolButton):
    def nextCheckState(self) -> None: ...
    def setTrackEnabled(self, enabled: bool) -> None: ...

class MenuTrackButton(TrackButton):
    optionPicked: Incomplete
    def setOptions(self, options: list[tuple[str, str]], selected: str | None = None) -> None: ...
    def selectedValue(self) -> str | None: ...

class TrackBar(QWidget):
    videoButton: Incomplete
    audioButton: Incomplete
    subtitleButton: Incomplete
    coverButton: Incomplete
    spinner: Incomplete
    def __init__(self, parent=None) -> None: ...
