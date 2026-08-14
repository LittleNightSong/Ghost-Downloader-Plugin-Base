from _typeshed import Incomplete

REASON_DOWNLOAD: str
REASON_BROWSER: str
SERVICE_CLASS: str
KEEPALIVE_CHANNEL: str
KEEPALIVE_NOTIF_ID: int

class BackgroundKeepAlive:
    def __init__(self) -> None: ...
    def holdFor(self, reason: str) -> None: ...
    def release(self, reason: str) -> None: ...
    def setSpeed(self, speed: int) -> None: ...

keepAlive: Incomplete

def requestIgnoreBatteryOptimizations() -> None: ...
