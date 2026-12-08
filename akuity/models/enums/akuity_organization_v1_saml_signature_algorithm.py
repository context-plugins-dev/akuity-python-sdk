from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1SamlSignatureAlgorithm(str, Enum):
    SAML_SIGNATURE_ALGORITHM_UNSPECIFIED = "SAML_SIGNATURE_ALGORITHM_UNSPECIFIED"
    SAML_SIGNATURE_ALGORITHM_RSA_SHA256 = "SAML_SIGNATURE_ALGORITHM_RSA_SHA256"
    SAML_SIGNATURE_ALGORITHM_RSA_SHA1 = "SAML_SIGNATURE_ALGORITHM_RSA_SHA1"

    __str__ = str.__str__


AkuityOrganizationV1SamlSignatureAlgorithmOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1SamlSignatureAlgorithm | str, open_enum_validator(AkuityOrganizationV1SamlSignatureAlgorithm)
]
