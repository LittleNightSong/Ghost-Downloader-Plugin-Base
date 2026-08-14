from PySide6.QtWidgets import QWidget
from _typeshed import Incomplete
from app.view.components.banners import WarningBanner
from collections.abc import Callable as Callable

class PermissionBanner(WarningBanner):
    iconWidget: Incomplete
    label: Incomplete
    grantButton: Incomplete
    hBoxLayout: Incomplete
    def __init__(self, onGrant: Callable[[], None], text: str = '', parent: QWidget | None = None) -> None: ...
