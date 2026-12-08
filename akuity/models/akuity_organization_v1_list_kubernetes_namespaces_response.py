from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AkuityOrganizationV1ListKubernetesNamespacesResponse(SdkBaseModel):
    namespaces: Optional[list[str]] = UNSET


class AkuityOrganizationV1ListKubernetesNamespacesResponseDict(TypedDict):
    namespaces: NotRequired[list[str]]
