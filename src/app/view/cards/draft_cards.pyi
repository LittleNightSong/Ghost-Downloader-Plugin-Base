from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from app.models.task import Task as Task
from app.view.dialogs.file_select import FileSelectDialog as FileSelectDialog

class DraftCard(QWidget):
    categoryPicked: Incomplete
    editRequested: Incomplete
    iconLabel: Incomplete
    nameLabel: Incomplete
    nameEdit: Incomplete
    sizeLabel: Incomplete
    categoryButton: Incomplete
    editButton: Incomplete
    def __init__(self, task: Task, categoryService, coroutineRunner, parent=None) -> None: ...
    @property
    def task(self) -> Task: ...
    def paintEvent(self, e) -> None: ...

class MultiFileDraftCard(DraftCard):
    fileSelectDialog: type[FileSelectDialog] | None
