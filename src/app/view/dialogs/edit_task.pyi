from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from app.models.task import Task as Task
from qfluentwidgets import MessageBoxBase

class EditTaskDialog(MessageBoxBase):
    titleLabel: Incomplete
    cardGroup: Incomplete
    progressBar: Incomplete
    def __init__(self, task: Task, cards: list[QWidget], parent=None) -> None: ...

class DraftEditDialog(EditTaskDialog):
    def accept(self) -> None: ...

class LiveEditDialog(EditTaskDialog):
    def __init__(self, task: Task, cards: list[QWidget], coroutineRunner, featureService, taskService, parent=None) -> None: ...
    def accept(self) -> None: ...
    def reject(self) -> None: ...
