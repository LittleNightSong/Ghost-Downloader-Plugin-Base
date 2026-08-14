from _typeshed import Incomplete
from app.services.category_service import Category
from qfluentwidgets import MessageBoxBase

class CategoryEditDialog(MessageBoxBase):
    ICON_CHOICES: Incomplete
    titleLabel: Incomplete
    nameEdit: Incomplete
    iconCombo: Incomplete
    extensionsEdit: Incomplete
    folderRow: Incomplete
    folderRowLayout: Incomplete
    folderEdit: Incomplete
    folderBrowseButton: Incomplete
    def __init__(self, parent=None, *, category: Category | None = None) -> None: ...
    def category(self) -> Category: ...
