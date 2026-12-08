from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1KubernetesPodStatus(str, Enum):
    KUBERNETES_POD_STATUS_UNSPECIFIED = "KUBERNETES_POD_STATUS_UNSPECIFIED"
    KUBERNETES_POD_STATUS_PENDING = "KUBERNETES_POD_STATUS_PENDING"
    KUBERNETES_POD_STATUS_RUNNING = "KUBERNETES_POD_STATUS_RUNNING"
    KUBERNETES_POD_STATUS_SUCCEEDED = "KUBERNETES_POD_STATUS_SUCCEEDED"
    KUBERNETES_POD_STATUS_FAILED = "KUBERNETES_POD_STATUS_FAILED"

    __str__ = str.__str__


AkuityOrganizationV1KubernetesPodStatusOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1KubernetesPodStatus | str, open_enum_validator(AkuityOrganizationV1KubernetesPodStatus)
]
