from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from app.services.category_service import Category as Category
from app.view.components.setting_card_group import CollapsibleSettingCard

class CategoryRowWidget(QWidget):
    editRequested: Incomplete
    removeRequested: Incomplete
    iconWidget: Incomplete
    nameLabel: Incomplete
    summaryLabel: Incomplete
    editButton: Incomplete
    removeButton: Incomplete
    def __init__(self, category: Category, parent=None) -> None: ...

class CategoryRulesCard(CollapsibleSettingCard):
    buttonContainer: Incomplete
    buttonLayout: Incomplete
    resetButton: Incomplete
    addButton: Incomplete
    def __init__(self, categoryService, parent=None) -> None: ...
