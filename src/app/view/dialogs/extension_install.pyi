from _typeshed import Incomplete
from pathlib import Path
from qfluentwidgets import MessageBoxBase

PREVIEW_SIZE: Incomplete
PREVIEW_GIF: str

class ExtensionInstallDialog(MessageBoxBase):
    previewLabel: Incomplete
    titleLabel: Incomplete
    stepsWidget: Incomplete
    def __init__(self, path: Path, parent=None) -> None: ...
