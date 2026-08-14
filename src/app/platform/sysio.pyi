from _typeshed import Incomplete
from ctypes import Structure, Union, wintypes
from os import pwrite as pwrite

INVALID_HANDLE_VALUE: int

class _dummy_s(Structure): ...
class _dummy_u(Union): ...
class OVERLAPPED(Structure): ...

WriteFile: Incomplete

def pwrite(fd: int | wintypes.HANDLE, data: bytes, offset: int) -> int: ...

FSCTL_SET_SPARSE: int
FILE_BEGIN: int
DeviceIoControl: Incomplete
SetFilePointerEx: Incomplete
SetEndOfFile: Incomplete

def ftruncate(fd: int | wintypes.HANDLE, size: int) -> None: ...
