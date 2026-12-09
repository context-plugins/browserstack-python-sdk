from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status1 import Status1OrStr


class AutomateSessionsJsonRequest(SdkBaseModel):
    status: Optional[Status1OrStr] = UNSET
    reason: Optional[str] = UNSET
    name: Optional[str] = UNSET


class AutomateSessionsJsonRequestDict(TypedDict):
    status: NotRequired[Status1OrStr]
    reason: NotRequired[str]
    name: NotRequired[str]
