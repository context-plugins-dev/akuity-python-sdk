from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityKargoV1PromotionGroupField(str, Enum):
    PROMOTION_GROUP_FIELD_UNSPECIFIED = "PROMOTION_GROUP_FIELD_UNSPECIFIED"
    PROMOTION_GROUP_FIELD_STAGES = "PROMOTION_GROUP_FIELD_STAGES"
    PROMOTION_GROUP_FIELD_PROJECTS = "PROMOTION_GROUP_FIELD_PROJECTS"
    PROMOTION_GROUP_FIELD_INITIATORS = "PROMOTION_GROUP_FIELD_INITIATORS"
    PROMOTION_GROUP_FIELD_INSTANCE_NAMES = "PROMOTION_GROUP_FIELD_INSTANCE_NAMES"
    PROMOTION_GROUP_FIELD_STATUS = "PROMOTION_GROUP_FIELD_STATUS"

    __str__ = str.__str__


AkuityKargoV1PromotionGroupFieldOrStr: TypeAlias = Annotated[
    AkuityKargoV1PromotionGroupField | str, open_enum_validator(AkuityKargoV1PromotionGroupField)
]
