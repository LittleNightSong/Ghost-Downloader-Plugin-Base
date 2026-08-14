from _typeshed import Incomplete
from qfluentwidgets import MessageBoxBase

class PresetEditDialog(MessageBoxBase):
    titleLabel: Incomplete
    nameEdit: Incomplete
    hostsEdit: Incomplete
    hostsHelpButton: Incomplete
    hostsRow: Incomplete
    profileButton: Incomplete
    uaEdit: Incomplete
    def __init__(self, parent=None, *, preset: dict | None = None) -> None: ...
    def validate(self) -> bool: ...
    def preset(self) -> dict: ...
