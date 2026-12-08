from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1AiMessageAdditionalContentType(str, Enum):
    AI_MESSAGE_ADDITIONAL_CONTENT_TYPE_UNSPECIFIED = "AI_MESSAGE_ADDITIONAL_CONTENT_TYPE_UNSPECIFIED"
    AI_MESSAGE_ADDITIONAL_CONTENT_TYPE_DIFF = "AI_MESSAGE_ADDITIONAL_CONTENT_TYPE_DIFF"
    AI_MESSAGE_ADDITIONAL_CONTENT_TYPE_MARKDOWN = "AI_MESSAGE_ADDITIONAL_CONTENT_TYPE_MARKDOWN"

    __str__ = str.__str__


AkuityOrganizationV1AiMessageAdditionalContentTypeOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1AiMessageAdditionalContentType | str,
    open_enum_validator(AkuityOrganizationV1AiMessageAdditionalContentType),
]
