from _typeshed import Incomplete
from qfluentwidgets import MessageBoxBase

RANGE_PATTERN: Incomplete
LIST_PATTERN: Incomplete
TOKEN_PATTERN: Incomplete

def expandTemplate(template: str) -> list[str]: ...

class BatchUrlDialog(MessageBoxBase):
    titleLabel: Incomplete
    helpButton: Incomplete
    titleRow: Incomplete
    templateEdit: Incomplete
    previewEdit: Incomplete
    countLabel: Incomplete
    def __init__(self, parent=None) -> None: ...
    def urls(self) -> list[str]: ...
