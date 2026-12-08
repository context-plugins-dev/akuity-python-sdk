from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityKargoV1PromotionField(str, Enum):
    PROMOTION_FIELD_UNSPECIFIED = "PROMOTION_FIELD_UNSPECIFIED"
    PROMOTION_FIELD_STAGES = "PROMOTION_FIELD_STAGES"
    PROMOTION_FIELD_PROJECTS = "PROMOTION_FIELD_PROJECTS"
    PROMOTION_FIELD_INITIATORS = "PROMOTION_FIELD_INITIATORS"
    PROMOTION_FIELD_PROMOTIONS = "PROMOTION_FIELD_PROMOTIONS"
    PROMOTION_FIELD_INSTANCE_NAMES = "PROMOTION_FIELD_INSTANCE_NAMES"

    __str__ = str.__str__


AkuityKargoV1PromotionFieldOrStr: TypeAlias = Annotated[
    AkuityKargoV1PromotionField | str, open_enum_validator(AkuityKargoV1PromotionField)
]
