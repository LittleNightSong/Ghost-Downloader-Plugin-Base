from _typeshed import Incomplete
from app.view.components.scroll_area import ScrollArea
from app.view.components.setting_card_group import CollapsibleSettingCardGroup

class SettingPage(ScrollArea):
    container: Incomplete
    vBoxLayout: Incomplete
    generalGroup: Incomplete
    categoryGroup: Incomplete
    associationGroup: Incomplete
    browserGroup: Incomplete
    aria2RpcGroup: Incomplete
    personalGroup: Incomplete
    softwareGroup: Incomplete
    aboutGroup: Incomplete
    emptyStatusWidget: Incomplete
    def __init__(self, featureService, browserService, coroutineRunner, categoryService, taskService, parent=None) -> None: ...
    def addSettingGroup(self, group: CollapsibleSettingCardGroup) -> None: ...
    @property
    def searchPlaceholder(self) -> str: ...
    def setSearchText(self, text: str) -> None: ...
    def resizeEvent(self, event) -> None: ...
    def showEvent(self, event) -> None: ...
