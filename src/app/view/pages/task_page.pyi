from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from app.models.task import Task as Task
from enum import IntEnum
from qfluentwidgets import CommandBarView

class FilterMode(IntEnum):
    ALL = 0
    ACTIVE = 1
    COMPLETED = 2

FILTER_TO_STATUSES: Incomplete
ROUTE_TO_FILTER: Incomplete

class SortField(IntEnum):
    CREATED_AT = 0
    NAME = 1
    SIZE = 2
    COMPLETED_AT = 3
    QUEUE_POSITION = 4

class TaskCommandBarView(CommandBarView):
    moveToFrontAction: Incomplete
    redownloadAction: Incomplete
    deleteAction: Incomplete
    copyUrlAction: Incomplete
    moveCategoryAction: Incomplete
    selectAllAction: Incomplete
    selectMissingAction: Incomplete
    invertSelectAction: Incomplete
    cancelAction: Incomplete
    def __init__(self, parent=None) -> None: ...

class EmptyStatusWidget(QWidget):
    iconWidget: Incomplete
    label: Incomplete
    borderRadius: int
    def __init__(self, icon, text, parent=None) -> None: ...
    def setText(self, text: str) -> None: ...
    def paintEvent(self, e) -> None: ...

class TaskPage(QWidget):
    ROW_SPACING: int
    SIDE_PADDING: int
    BOTTOM_PADDING: int
    VIEWPORT_BUFFER: int
    scrollArea: Incomplete
    scrollWidget: Incomplete
    emptyStatusWidget: Incomplete
    toolBar: Incomplete
    startAllButton: Incomplete
    pauseAllButton: Incomplete
    selectButton: Incomplete
    planButton: Incomplete
    rateLimitButton: Incomplete
    speedBadge: Incomplete
    sortButton: Incomplete
    categoryFilterButton: Incomplete
    sortMenu: Incomplete
    sortFieldGroup: Incomplete
    sortOrderGroup: Incomplete
    createdAtSortAction: Incomplete
    completedAtSortAction: Incomplete
    nameSortAction: Incomplete
    sizeSortAction: Incomplete
    queuePositionSortAction: Incomplete
    ascendingAction: Incomplete
    descendingAction: Incomplete
    filterSegment: Incomplete
    categoryFilterMenu: Incomplete
    categoryFilterGroup: Incomplete
    commandView: Incomplete
    def __init__(self, taskService, featureService, categoryService, speedMeter, plan=None, parent=None) -> None: ...
    def setFilterMode(self, mode: FilterMode) -> None: ...
    def setCategoryFilter(self, categoryId: str) -> None: ...
    def setSortField(self, field: SortField) -> None: ...
    def setSortOrder(self, ascending: bool) -> None: ...
    @property
    def searchPlaceholder(self) -> str: ...
    def setSearchText(self, text: str) -> None: ...
    def startAll(self) -> None: ...
    def pauseAll(self) -> None: ...
    def selectAll(self) -> None: ...
    def invertSelection(self) -> None: ...
    def selectMissing(self) -> None: ...
    def setSelectionMode(self, enter: bool) -> None: ...
    @property
    def isSelectionMode(self) -> bool: ...
    @property
    def isSortAscending(self) -> bool: ...
    def keyPressEvent(self, event) -> None: ...
    def resizeEvent(self, event) -> None: ...
    def showEvent(self, event) -> None: ...
