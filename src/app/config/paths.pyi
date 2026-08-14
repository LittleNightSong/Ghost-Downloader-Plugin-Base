from _typeshed import Incomplete
from pathlib import Path

executableDir: Incomplete
APP_DATA_DIR: str
PORTABLE_PATH: Incomplete
USER_PATH: Incomplete

def isPortable() -> bool: ...
def migrate(target: Path) -> None: ...
