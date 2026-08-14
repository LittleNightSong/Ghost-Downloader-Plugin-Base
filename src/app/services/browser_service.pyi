from PySide6.QtCore import QObject
from PySide6.QtWebSockets import QWebSocket
from _typeshed import Incomplete
from app.models.task import Task as Task, TaskOptions as TaskOptions
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

EXTENSION_UNPACK_DIR: Incomplete

async def extractBrowserExtension() -> Path: ...

@dataclass
class BrowserClientSession:
    socket: QWebSocket
    isAuthenticated: bool = ...
    isSubscribedToTasks: bool = ...
    lastSnapshot: str | None = ...
    extensionVersion: str = ...
    installType: str = ...

class MessageType(StrEnum):
    ERROR = 'error'
    HELLO = 'hello'
    HELLO_ACK = 'hello_ack'
    PAIR_REQUEST = 'pair_request'
    PAIR_RESULT = 'pair_result'
    SUBSCRIBE_TASKS = 'subscribe_tasks'
    TASK_SNAPSHOT = 'task_snapshot'
    CREATE_TASK = 'create_task'
    CREATE_TASK_RESULT = 'create_task_result'
    TASK_ACTION = 'task_action'
    TASK_ACTION_RESULT = 'task_action_result'
    RELOAD = 'reload'

class ErrorCode(StrEnum):
    BAD_REQUEST = 'bad_request'
    PROTOCOL_MISMATCH = 'protocol_mismatch'
    UNAUTHORIZED = 'unauthorized'

class TaskAction(StrEnum):
    TOGGLE_PAUSE = 'toggle_pause'
    CANCEL = 'cancel'
    REMOVE = 'remove'
    REDOWNLOAD = 'redownload'
    OPEN_FILE = 'open_file'
    OPEN_FOLDER = 'open_folder'

class TaskSource(StrEnum):
    DOWNLOAD = 'download'
    RESOURCE = 'resource'
    RESOURCE_MERGE = 'resource_merge'
    PAGE_MEDIA = 'page_media'

class CreateTaskStatus(StrEnum):
    CREATED = 'created'
    DRAFTED = 'drafted'
    REJECTED = 'rejected'

PROTOCOL_VERSION: int

def toStr(data: dict, key: str, default: str = '') -> str: ...
def toInt(data: dict, key: str, default: int) -> int: ...

class BrowserService(QObject):
    pairRequested: Incomplete
    taskDraftRequested: Incomplete
    extensionUpdated: Incomplete
    connectionChanged: Incomplete
    protocolMismatched: Incomplete
    def __init__(self, coroutineRunner, taskService, parse, parent=None) -> None: ...
    @property
    def token(self) -> str: ...
    @property
    def boundPort(self) -> int: ...
    @property
    def connectionSummary(self) -> tuple[str, str]: ...
    def regenerateToken(self) -> str: ...
    def start(self) -> None: ...
    def stop(self) -> None: ...
    def setEnabled(self, enabled: bool) -> None: ...
    def approvePair(self, session: BrowserClientSession, requestId: str) -> None: ...
    def rejectPair(self, session: BrowserClientSession, requestId: str) -> None: ...
