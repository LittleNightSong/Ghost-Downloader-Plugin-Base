from PySide6.QtCore import QObject
from _typeshed import Incomplete

class ClipboardListener(QObject):
    urlsDetected: Incomplete
    def __init__(self, matchPassive, parent=None) -> None: ...
    def setEnabled(self, enabled: bool) -> None: ...
