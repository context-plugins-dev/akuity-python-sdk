from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AkuityOrganizationV1SamlProtocolBinding(str, Enum):
    SAML_PROTOCOL_BINDING_UNSPECIFIED = "SAML_PROTOCOL_BINDING_UNSPECIFIED"
    SAML_PROTOCOL_BINDING_HTTP_REDIRECT = "SAML_PROTOCOL_BINDING_HTTP_REDIRECT"
    SAML_PROTOCOL_BINDING_HTTP_POST = "SAML_PROTOCOL_BINDING_HTTP_POST"

    __str__ = str.__str__


AkuityOrganizationV1SamlProtocolBindingOrStr: TypeAlias = Annotated[
    AkuityOrganizationV1SamlProtocolBinding | str, open_enum_validator(AkuityOrganizationV1SamlProtocolBinding)
]
