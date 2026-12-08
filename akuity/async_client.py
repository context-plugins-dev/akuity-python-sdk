from __future__ import annotations

from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_key_service import AsyncApiKeyService
from .apis.argo_cd_service import AsyncArgoCdService
from .apis.auth_service import AsyncAuthService
from .apis.custom_role_service import AsyncCustomRoleService
from .apis.extension_service import AsyncExtensionService
from .apis.kargo_service import AsyncKargoService
from .apis.organization_service import AsyncOrganizationService
from .apis.system_service import AsyncSystemService
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAkuityClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncBasicAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    BasicAuthCredentials,
    BasicAuthCredentialsOrDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAkuityClient(BaseAkuityClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        basic_auth: BasicAuthCredentialsOrDict | Callable[[], Awaitable[BasicAuthCredentials]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            basic_auth=(
                AsyncBasicAuthScheme(basic_auth) if basic_auth is not None else UnconfiguredAuthScheme("basic_auth")
            ),
        )

    @cached_property
    def api_key_service(self) -> AsyncApiKeyService:
        return AsyncApiKeyService(self._raw_client, self._server, self._auth)

    @cached_property
    def argo_cd_service(self) -> AsyncArgoCdService:
        return AsyncArgoCdService(self._raw_client, self._server, self._auth)

    @cached_property
    def auth_service(self) -> AsyncAuthService:
        return AsyncAuthService(self._raw_client, self._server, self._auth)

    @cached_property
    def custom_role_service(self) -> AsyncCustomRoleService:
        return AsyncCustomRoleService(self._raw_client, self._server, self._auth)

    @cached_property
    def extension_service(self) -> AsyncExtensionService:
        return AsyncExtensionService(self._raw_client, self._server, self._auth)

    @cached_property
    def kargo_service(self) -> AsyncKargoService:
        return AsyncKargoService(self._raw_client, self._server, self._auth)

    @cached_property
    def organization_service(self) -> AsyncOrganizationService:
        return AsyncOrganizationService(self._raw_client, self._server, self._auth)

    @cached_property
    def system_service(self) -> AsyncSystemService:
        return AsyncSystemService(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAkuityClient
