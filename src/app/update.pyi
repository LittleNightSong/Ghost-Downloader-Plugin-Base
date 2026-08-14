from PySide6.QtWidgets import QWidget
from app.config.cfg import cfg as cfg, proxy as proxy
from dataclasses import dataclass
from typing import Any

RELEASE_API: str

@dataclass(frozen=True)
class ReleaseAsset:
    name: str
    size: int
    downloadCount: int
    downloadUrl: str

@dataclass(frozen=True)
class Release:
    version: str
    publishedAt: str
    body: str
    pageUrl: str
    prerelease: bool
    assets: list[ReleaseAsset]
    @classmethod
    def fromResponse(cls, data: dict[str, Any]) -> Release: ...

async def fetchRelease() -> Release: ...
async def fetchGitHubLatestTag(repo: str) -> str: ...
def isOutdated(release: Release) -> bool: ...
def bestAsset(release: Release) -> ReleaseAsset | None: ...
def assetScore(name: str) -> int: ...
def showReleaseDialog(release: Release, parent: QWidget, coroutineRunner, featureService, taskService) -> None: ...
def addBestAssetTask(release: Release, parent: QWidget, coroutineRunner, featureService, taskService) -> None: ...
def addAssetTask(asset: ReleaseAsset, parent: QWidget, coroutineRunner, featureService, taskService) -> None: ...
