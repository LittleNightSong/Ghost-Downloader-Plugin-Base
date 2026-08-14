from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete

TASK_PAGE_INDEX: int

class MobileMainWindow(QWidget):
    stackedWidget: Incomplete
    navigationBar: Incomplete
    permissionBanner: Incomplete
    notificationBanner: Incomplete
    taskPage: Incomplete
    settingPage: Incomplete
    searchEdit: Incomplete
    addButton: Incomplete
    vBoxLayout: Incomplete
    def __init__(self, taskService, featureService, browserService, categoryService, speedMeter, coroutineRunner) -> None: ...
    def changeEvent(self, event) -> None: ...
    def alertException(self, message: str) -> None: ...
    def resizeEvent(self, event) -> None: ...
    def paintEvent(self, event) -> None: ...
