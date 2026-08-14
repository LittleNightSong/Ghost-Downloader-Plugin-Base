from _typeshed import Incomplete
from app.view.components.setting_card_group import CollapsibleSettingCardGroup as CollapsibleSettingCardGroup
from app.view.pages.setting_page import SettingPage

QWIDGETSIZE_MAX: Incomplete

class MobileSettingPage(SettingPage):
    def __init__(self, featureService, browserService, coroutineRunner, categoryService, taskService, parent=None) -> None: ...
    def showEvent(self, event) -> None: ...
    def addSettingGroup(self, group: CollapsibleSettingCardGroup): ...
