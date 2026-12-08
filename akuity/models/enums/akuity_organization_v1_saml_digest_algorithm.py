from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1SamlDigestAlgorithm(str, Enum):
    SAML_DIGEST_ALGORITHM_UNSPECIFIED = "SAML_DIGEST_ALGORITHM_UNSPECIFIED"
    SAML_DIGEST_ALGORITHM_SHA256 = "SAML_DIGEST_ALGORITHM_SHA256"
    SAML_DIGEST_ALGORITHM_SHA1 = "SAML_DIGEST_ALGORITHM_SHA1"

    __str__ = str.__str__


AkuityOrganizationV1SamlDigestAlgorithmOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1SamlDigestAlgorithm | str, open_enum_validator(AkuityOrganizationV1SamlDigestAlgorithm)
]
