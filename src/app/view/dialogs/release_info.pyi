from _typeshed import Incomplete
from app.update import Release as Release, ReleaseAsset as ReleaseAsset
from qfluentwidgets import MessageBoxBase

class ReleaseInfoDialog(MessageBoxBase):
    versionLabel: Incomplete
    dateLabel: Incomplete
    prereleaseLabel: Incomplete
    detailButton: Incomplete
    sponsorButton: Incomplete
    descriptionEdit: Incomplete
    assetView: Incomplete
    assetModel: Incomplete
    titleLayout: Incomplete
    def __init__(self, release: Release, parent=None) -> None: ...
    def selectedAsset(self) -> ReleaseAsset | None: ...
    def validate(self) -> bool: ...
