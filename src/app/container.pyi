from _typeshed import Incomplete
from struct import unpack as unpack
from typing import NamedTuple

class SegmentRange(NamedTuple):
    patchedHeader: Incomplete
    segStart: Incomplete
    segEnd: Incomplete
    segStartTime: Incomplete
    segDuration: Incomplete

def buildMp4SegmentRange(headerData: bytes, startTime: int, endTime: int) -> SegmentRange: ...
def buildWebmSegmentRange(headerData: bytes, startTime: int, endTime: int) -> SegmentRange: ...

EBML_ID_SEGMENT: int
EBML_ID_CUES: int
EBML_ID_CUE_POINT: int
EBML_ID_CUE_TIME: int
EBML_ID_CUE_TRACK_POSITIONS: int
EBML_ID_CUE_CLUSTER_POSITION: int
EBML_MASTER_IDS: Incomplete
