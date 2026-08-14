from PySide6.QtWidgets import QWidget as QWidget
from _typeshed import Incomplete
from app.models.task import Task as Task
from qfluentwidgets import MessageBoxBase

class FileSelectDialog(MessageBoxBase):
    titleLabel: Incomplete
    summaryLabel: Incomplete
    treeView: Incomplete
    treeModel: Incomplete
    selectAllButton: Incomplete
    clearButton: Incomplete
    invertButton: Incomplete
    selectByTypeButton: Incomplete
    selectByTypeMenu: Incomplete
    def __init__(self, task: Task, categoryService, parent=None) -> None: ...
    def selectedIndexes(self) -> set[int]: ...
    def validate(self) -> bool: ...
