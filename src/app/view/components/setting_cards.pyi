from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from app.view.components.setting_card_group import CollapsibleSettingCard
from qfluentwidgets import ConfigItem as ConfigItem, LineEdit, RangeConfigItem as RangeConfigItem, SettingCard

HOST_PATTERN: Incomplete
PORT_PATTERN: Incomplete

class ErrorVisibleLineEdit(LineEdit):
    def paintEvent(self, e) -> None: ...

class SpinBoxSettingCard(SettingCard):
    spinBox: Incomplete
    def __init__(self, icon, title: str, content: str = '', suffix: str = '', configItem: RangeConfigItem = None, parent=None, singleStep: int = 50, division: float = 1) -> None: ...
    def eventFilter(self, watched, event): ...
    def leaveEvent(self, event) -> None: ...

class PercentSpinBoxSettingCard(SettingCard):
    spinBox: Incomplete
    def __init__(self, icon, title: str, content: str = '', configItem: RangeConfigItem = None, parent=None, singleStep: float = 25) -> None: ...
    def eventFilter(self, watched, event): ...
    def leaveEvent(self, event) -> None: ...

class LineEditSettingCard(SettingCard):
    lineEdit: Incomplete
    def __init__(self, icon, title: str, content: str = '', configItem: ConfigItem = None, parent=None, placeholder: str = '', isPassword: bool = False) -> None: ...

class ProxySettingCard(CollapsibleSettingCard):
    choiceLabel: Incomplete
    radioWidget: Incomplete
    radioLayout: Incomplete
    buttonGroup: Incomplete
    offRadio: Incomplete
    autoRadio: Incomplete
    customRadio: Incomplete
    customWidget: Incomplete
    customLayout: Incomplete
    protocolCombo: Incomplete
    ipEdit: Incomplete
    portEdit: Incomplete
    credWidget: Incomplete
    credLayout: Incomplete
    userEdit: Incomplete
    passEdit: Incomplete
    compatBanner: Incomplete
    def __init__(self, configItem: ConfigItem, featureService=None, parent=None) -> None: ...
    def setExpand(self, isExpand) -> None: ...
    def leaveEvent(self, event) -> None: ...

class SelectFolderSettingCard(SettingCard):
    pathChanged: Incomplete
    browseButton: Incomplete
    restoreButton: Incomplete
    def __init__(self, configItem: ConfigItem, defaultPath: str, title: str, parent=None) -> None: ...

class PresetRowWidget(QWidget):
    editRequested: Incomplete
    removeRequested: Incomplete
    toggled: Incomplete
    iconWidget: Incomplete
    nameLabel: Incomplete
    descLayout: Incomplete
    switchButton: Incomplete
    editButton: Incomplete
    removeButton: Incomplete
    def __init__(self, index: int, preset: dict, parent=None) -> None: ...

class IdentitySettingCard(CollapsibleSettingCard):
    choiceLabel: Incomplete
    profileButton: Incomplete
    profileWidget: Incomplete
    profileLayout: Incomplete
    profileIcon: Incomplete
    profileTitleLabel: Incomplete
    profileDescLabel: Incomplete
    buttonContainer: Incomplete
    buttonLayout: Incomplete
    addButton: Incomplete
    def __init__(self, parent=None) -> None: ...

class HeadersPresetRow(QWidget):
    radioButton: Incomplete
    countLabel: Incomplete
    editButton: Incomplete
    removeButton: Incomplete
    def __init__(self, index: int, preset: dict, parent=None, *, isCurrent: bool, canRemove: bool, onPick, onEdit, onRemove) -> None: ...

class HeadersPresetSettingCard(CollapsibleSettingCard):
    choiceLabel: Incomplete
    buttonContainer: Incomplete
    buttonLayout: Incomplete
    addButton: Incomplete
    def __init__(self, parent=None) -> None: ...

class SelectFileCard(SettingCard):
    pathChanged: Incomplete
    chooseFileButton: Incomplete
    clearButton: Incomplete
    def __init__(self, icon, title: str, hint: str = '', configItem: ConfigItem = None, parent=None) -> None: ...

class RuntimeCard(SettingCard):
    installButton: Incomplete
    refreshButton: Incomplete
    deleteButton: Incomplete
    def __init__(self, runtimeStatusService, coroutineRunner, taskService, runtime, parent=None) -> None: ...
    def refreshStatus(self) -> None: ...
    def updateStatus(self, status) -> None: ...
