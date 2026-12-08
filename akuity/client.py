from __future__ import annotations

from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_key_service import ApiKeyService
from .apis.argo_cd_service import ArgoCdService
from .apis.auth_service import AuthService
from .apis.custom_role_service import CustomRoleService
from .apis.extension_service import ExtensionService
from .apis.kargo_service import KargoService
from .apis.organization_service import OrganizationService
from .apis.system_service import SystemService
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAkuityClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    BasicAuthCredentials,
    BasicAuthCredentialsOrDict,
    BasicAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AkuityClient(BaseAkuityClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        basic_auth: BasicAuthCredentialsOrDict | Callable[[], BasicAuthCredentials] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AkuityClient/v1 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "v1"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if basic_auth is None:
            basic_auth = BasicAuthCredentials.from_environment(
                username_env="AKUITY_BASIC_AUTH_USERNAME", password_env="AKUITY_BASIC_AUTH_PASSWORD"
            )
        self._auth = AuthSchemes(
            basic_auth=BasicAuthScheme(basic_auth) if basic_auth is not None else UnconfiguredAuthScheme("basic_auth")
        )

    @cached_property
    def api_key_service(self) -> ApiKeyService:
        return ApiKeyService(self._raw_client, self._server, self._auth)

    @cached_property
    def argo_cd_service(self) -> ArgoCdService:
        return ArgoCdService(self._raw_client, self._server, self._auth)

    @cached_property
    def auth_service(self) -> AuthService:
        return AuthService(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_role_service(self) -> CustomRoleService:
        return CustomRoleService(self._raw_client, self._server, self._auth)

    @cached_property
    def extension_service(self) -> ExtensionService:
        return ExtensionService(self._raw_client, self._server, self._auth)

    @cached_property
    def kargo_service(self) -> KargoService:
        return KargoService(self._raw_client, self._server, self._auth)

    @cached_property
    def organization_service(self) -> OrganizationService:
        return OrganizationService(self._raw_client, self._server, self._auth)

    @cached_property
    def system_service(self) -> SystemService:
        return SystemService(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AkuityClient
