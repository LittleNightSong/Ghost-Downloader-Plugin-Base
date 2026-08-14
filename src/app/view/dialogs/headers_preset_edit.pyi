from _typeshed import Incomplete
from qfluentwidgets import MessageBoxBase

class HeadersPresetEditDialog(MessageBoxBase):
    nameEdit: Incomplete
    editor: Incomplete
    scrollArea: Incomplete
    titleRow: Incomplete
    def __init__(self, parent=None, *, preset: dict) -> None: ...
    def validate(self) -> bool: ...
    def preset(self) -> dict: ...
