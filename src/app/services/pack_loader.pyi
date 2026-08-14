from app.models.pack import FeaturePack as FeaturePack
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class PackManifest:
    name: str
    className: str
    entryPath: Path
    folder: Path
    dependencies: tuple[str, ...]
    @classmethod
    def fromDir(cls, packDir: Path) -> PackManifest | None: ...

def loadPacks(featuresDir: Path, services=None) -> list[FeaturePack]: ...
def orderedByDependency(manifests: list[PackManifest]) -> list[PackManifest]: ...
def loadManifest(manifest: PackManifest, services=None) -> FeaturePack | None: ...
