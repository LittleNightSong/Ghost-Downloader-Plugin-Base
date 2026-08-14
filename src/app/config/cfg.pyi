from PySide6.QtCore import QRect
from _typeshed import Incomplete
from enum import Enum
from qfluentwidgets import ConfigSerializer, ConfigValidator, QConfig, Theme

BASE_HEADERS: Incomplete

class Language(Enum):
    CHINESE_SIMPLIFIED = ...
    CHINESE_TRADITIONAL = ...
    CANTONESE = ...
    ENGLISH_UNITED_STATES = ...
    JAPANESE = ...
    RUSSIAN = ...
    PORTUGUESE_BRAZIL = ...
    AUTO = ...

LANGUAGE_TEXTS: Incomplete

class CloseMode(Enum):
    ASK = 'Ask'
    BACKGROUND = 'Background'
    QUIT = 'Quit'

class ProxyValidator(ConfigValidator):
    PATTERN: Incomplete
    def validate(self, value: str) -> bool: ...
    def correct(self, value) -> str: ...

class GeometrySerializer(ConfigSerializer):
    def serialize(self, value: QRect) -> str: ...
    def deserialize(self, value: str) -> QRect: ...

class LanguageSerializer(ConfigSerializer):
    def serialize(self, language): ...
    def deserialize(self, value: str): ...

class ThemeSerializer(ConfigSerializer):
    def serialize(self, theme: Theme) -> str: ...
    def deserialize(self, value: str) -> Theme: ...

class StringListValidator(ConfigValidator):
    def validate(self, value) -> bool: ...
    def correct(self, value) -> list: ...

class CategoryListValidator(ConfigValidator):
    def validate(self, value) -> bool: ...
    def correct(self, value) -> list: ...

class JsonConfigSerializer(ConfigSerializer):
    def __init__(self, expected: type, fallback) -> None: ...
    def serialize(self, value) -> str: ...
    def deserialize(self, value: str): ...

class ClientProfileValidator(ConfigValidator):
    def validate(self, value) -> bool: ...
    def correct(self, value) -> str: ...

class IdentityPresetListValidator(ConfigValidator):
    REQUIRED_KEYS: Incomplete
    def validate(self, value) -> bool: ...
    def correct(self, value) -> list: ...

class HeadersValidator(ConfigValidator):
    def validate(self, value) -> bool: ...
    def correct(self, value) -> dict: ...

class HeadersPresetListValidator(ConfigValidator):
    def validate(self, value) -> bool: ...
    def correct(self, value) -> list: ...

class Config(QConfig):
    themeMode: Incomplete
    downloadFolder: Incomplete
    memoryDownloadFolders: Incomplete
    maxTaskNum: Incomplete
    isSpeedLimitEnabled: Incomplete
    speedLimitation: Incomplete
    shouldVerifySsl: Incomplete
    proxyServer: Incomplete
    preBlockNum: Incomplete
    autoSpeedUp: Incomplete
    shouldPreserveLastModified: Incomplete
    shouldDeleteFilesOnRemove: Incomplete
    maxReassignSize: Incomplete
    isCategoryEnabled: Incomplete
    categoryRules: Incomplete
    isBrowserExtensionEnabled: Incomplete
    browserExtensionPairToken: Incomplete
    browserExtensionPort: Incomplete
    shouldDraftTakenDownload: Incomplete
    isUrlSchemeRegistered: Incomplete
    isAria2RpcEnabled: Incomplete
    aria2RpcPort: Incomplete
    aria2RpcToken: Incomplete
    aria2RpcEmulateFingerprint: Incomplete
    backgroundEffect: Incomplete
    dpiScale: Incomplete
    language: Incomplete
    shouldCheckUpdateAtStartup: Incomplete
    shouldRunAtLogin: Incomplete
    closeMode: Incomplete
    isClipboardListenerEnabled: Incomplete
    geometry: Incomplete
    hasCompletedOobe: Incomplete
    expandedSettingGroups: Incomplete
    settingGroupOrder: Incomplete
    clientProfile: Incomplete
    shouldUseSystemDns: Incomplete
    headersPresets: Incomplete
    currentHeadersPreset: Incomplete
    identityPresets: Incomplete

cfg: Incomplete

def currentHeadersPresetIndex() -> int: ...
def currentHeaders() -> dict: ...
def toProxyUrl(url: str) -> str: ...
def proxy() -> str | None: ...
