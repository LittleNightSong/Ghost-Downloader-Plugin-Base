from _typeshed import Incomplete
from qfluentwidgets import MessageBoxBase

class PlanTaskDialog(MessageBoxBase):
    titleLabel: Incomplete
    contentLabel: Incomplete
    radioGroup: Incomplete
    shutdownButton: Incomplete
    restartButton: Incomplete
    sleepButton: Incomplete
    openFileButton: Incomplete
    pathContainer: Incomplete
    pathLayout: Incomplete
    pathEdit: Incomplete
    browseButton: Incomplete
    def __init__(self, parent=None) -> None: ...
    def selectedAction(self) -> int: ...
    def selectedFilePath(self) -> str: ...
    def validate(self) -> bool: ...
