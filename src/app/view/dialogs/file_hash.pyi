from PySide6.QtCore import QThread
from _typeshed import Incomplete
from qfluentwidgets import MessageBoxBase

class FileHashWorker(QThread):
    progressChanged: Incomplete
    hashSucceeded: Incomplete
    hashFailed: Incomplete
    def __init__(self, filePath: str, algorithm: str, parent=None) -> None: ...
    def run(self) -> None: ...

class FileHashDialog(MessageBoxBase):
    hashReady: Incomplete
    titleLabel: Incomplete
    algorithmCombo: Incomplete
    statusLabel: Incomplete
    progressBar: Incomplete
    def __init__(self, filePath: str, parent=None) -> None: ...
    def selectedAlgorithm(self) -> str: ...
    def accept(self) -> None: ...
    def reject(self) -> None: ...
