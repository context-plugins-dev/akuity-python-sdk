from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.akuity_organization_v1_saml_digest_algorithm import AkuityOrganizationV1SamlDigestAlgorithmOrStr
from .enums.akuity_organization_v1_saml_protocol_binding import AkuityOrganizationV1SamlProtocolBindingOrStr
from .enums.akuity_organization_v1_saml_signature_algorithm import AkuityOrganizationV1SamlSignatureAlgorithmOrStr


class AkuityOrganizationV1SamlssoConnectionDetails(SdkBaseModel):
    base64_encoded_signing_cert: Optional[str] = Field(default=UNSET, alias="base64EncodedSigningCert")
    digest_algorithm: Optional[AkuityOrganizationV1SamlDigestAlgorithmOrStr] = Field(
        default=UNSET, alias="digestAlgorithm"
    )
    disable_sign_out: Optional[bool] = Field(default=UNSET, alias="disableSignOut")
    protocol_binding: Optional[AkuityOrganizationV1SamlProtocolBindingOrStr] = Field(
        default=UNSET, alias="protocolBinding"
    )
    sign_in_endpoint: Optional[str] = Field(default=UNSET, alias="signInEndpoint")
    sign_out_endpoint: Optional[str] = Field(default=UNSET, alias="signOutEndpoint")
    sign_request: Optional[bool] = Field(default=UNSET, alias="signRequest")
    signature_algorithm: Optional[AkuityOrganizationV1SamlSignatureAlgorithmOrStr] = Field(
        default=UNSET, alias="signatureAlgorithm"
    )


class AkuityOrganizationV1SamlssoConnectionDetailsDict(TypedDict):
    base64_encoded_signing_cert: NotRequired[str]
    digest_algorithm: NotRequired[AkuityOrganizationV1SamlDigestAlgorithmOrStr]
    disable_sign_out: NotRequired[bool]
    protocol_binding: NotRequired[AkuityOrganizationV1SamlProtocolBindingOrStr]
    sign_in_endpoint: NotRequired[str]
    sign_out_endpoint: NotRequired[str]
    sign_request: NotRequired[bool]
    signature_algorithm: NotRequired[AkuityOrganizationV1SamlSignatureAlgorithmOrStr]
