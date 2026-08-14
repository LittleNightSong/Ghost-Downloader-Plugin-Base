from _typeshed import Incomplete
from qfluentwidgets import MessageBoxBase

class SubtitleSelectDialog(MessageBoxBase):
    titleLabel: Incomplete
    summaryLabel: Incomplete
    selectAllButton: Incomplete
    clearButton: Incomplete
    treeView: Incomplete
    treeModel: Incomplete
    def __init__(self, choices: list[tuple[str, str]], selected: list[str], parent=None) -> None: ...
    def selectedLanguages(self) -> list[str]: ...
