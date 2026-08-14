from _typeshed import Incomplete
from app.models.task import Task as Task, TaskStatus
from app.view.components.labels import IconBodyLabel
from dataclasses import dataclass, field
from qfluentwidgets import CardWidget, FluentIcon, MessageBoxBase as MessageBoxBase, PrimaryToolButton, RoundMenu, ToolButton, TransparentToolButton
from typing import Callable

@dataclass(frozen=True)
class FieldSpec:
    name: str
    icon: FluentIcon
    formats: dict[TaskStatus | None, Callable]

@dataclass(frozen=True)
class ButtonState:
    icon: FluentIcon | None = ...
    visible: bool = ...
    enabled: bool = ...

BUTTON_DEFAULT: Incomplete
BUTTON_HIDDEN: Incomplete

@dataclass(frozen=True)
class ButtonSpec:
    name: str
    icon: FluentIcon
    tooltip: str
    buttonType: type = ...
    states: dict[TaskStatus | None, Callable] | None = ...
    default: ButtonState = field(default=BUTTON_DEFAULT)

def toEtaText(task: Task, speed: int, received: int) -> str: ...
def toSizeText(task: Task, speed: int, received: int) -> str | None: ...

SPEED_FIELD: Incomplete
ETA_FIELD: Incomplete
SIZE_FIELD: Incomplete
TOGGLE_BUTTON: Incomplete
SELECT_FILES_BUTTON: Incomplete
VERIFY_HASH_BUTTON: Incomplete
OPEN_FILE_BUTTON: Incomplete
OPEN_FOLDER_BUTTON: Incomplete
DELETE_BUTTON: Incomplete

class TaskCard(CardWidget):
    ROW_HEIGHT: int
    selectionChanged: Incomplete
    dragRequested: Incomplete
    infoFields: list[FieldSpec]
    nameFormats: dict[TaskStatus, Callable[[Task, float | int, int], str | None]]
    buttons: list[ButtonSpec]
    speedLabel: IconBodyLabel
    etaLabel: IconBodyLabel
    sizeLabel: IconBodyLabel
    toggleButton: PrimaryToolButton
    selectFilesButton: ToolButton
    verifyHashButton: ToolButton
    openFileButton: ToolButton
    openFolderButton: ToolButton
    deleteButton: TransparentToolButton
    checkBox: Incomplete
    iconLabel: Incomplete
    nameLabel: Incomplete
    statusLabel: Incomplete
    progressBar: Incomplete
    def __init__(self, task: Task, taskService, featureService, categoryService, parent=None) -> None: ...
    @property
    def task(self) -> Task: ...
    def refresh(self, force: bool = False) -> None: ...
    def setSelectionMode(self, enter: bool) -> None: ...
    def isChecked(self) -> bool: ...
    def setChecked(self, checked: bool) -> None: ...
    def createContextMenu(self) -> RoundMenu: ...
    def mousePressEvent(self, e) -> None: ...
    def mouseMoveEvent(self, e) -> None: ...
    def mouseReleaseEvent(self, e) -> None: ...
    def mouseDoubleClickEvent(self, e) -> None: ...
    def contextMenuEvent(self, e) -> None: ...
    def paintEvent(self, e) -> None: ...
    def resizeEvent(self, e) -> None: ...

class MultiFileTaskCard(TaskCard):
    fileSelectDialog: type[MessageBoxBase] | None
