from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1DeliveryMethod(str, Enum):
    DELIVERY_METHOD_UNSPECIFIED = "DELIVERY_METHOD_UNSPECIFIED"
    DELIVERY_METHOD_WEBHOOK = "DELIVERY_METHOD_WEBHOOK"
    DELIVERY_METHOD_EMAIL = "DELIVERY_METHOD_EMAIL"

    __str__ = str.__str__


AkuityOrganizationV1DeliveryMethodOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1DeliveryMethod | str, open_enum_validator(AkuityOrganizationV1DeliveryMethod)
]
