from enum import IntEnum

class PlanAction(IntEnum):
    SHUTDOWN = 0
    RESTART = 1
    SLEEP = 2
    OPEN_FILE = 3

class Plan:
    action: PlanAction | None
    filePath: str
    def __init__(self, allCompleted) -> None: ...
    def set(self, action: PlanAction, filePath: str = '', onCleared=None) -> None: ...
    def clear(self) -> None: ...
    def trigger(self) -> None: ...
