from PySide6.QtCore import Qt as Qt
from _typeshed import Incomplete
from app.models.task import Task as Task
from app.view.cards.task_cards import TaskCard as TaskCard
from app.view.pages.task_page import TaskPage

class MobileTaskPage(TaskPage):
    selectionModeChanged: Incomplete
    def __init__(self, taskService, featureService, categoryService, speedMeter, parent=None) -> None: ...
    def setSelectionMode(self, enter: bool) -> None: ...
    def resizeEvent(self, event) -> None: ...
