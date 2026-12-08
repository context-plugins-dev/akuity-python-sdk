from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.auth_service_get_device_code_error import (
    AuthServiceGetDeviceCodeErrorBody,
    auth_service_get_device_code_error_mapper,
)
from ..errors.auth_service_get_device_token_error import (
    AuthServiceGetDeviceTokenErrorBody,
    auth_service_get_device_token_error_mapper,
)
from ..errors.auth_service_get_oidc_provider_details_error import (
    AuthServiceGetOidcProviderDetailsErrorBody,
    auth_service_get_oidc_provider_details_error_mapper,
)
from ..errors.auth_service_refresh_access_token_error import (
    AuthServiceRefreshAccessTokenErrorBody,
    auth_service_refresh_access_token_error_mapper,
)
from ..models.akuity_auth_v1_get_device_code_response import AkuityAuthV1GetDeviceCodeResponse
from ..models.akuity_auth_v1_get_device_token_request import (
    AkuityAuthV1GetDeviceTokenRequest,
    AkuityAuthV1GetDeviceTokenRequestDict,
)
from ..models.akuity_auth_v1_get_device_token_response import AkuityAuthV1GetDeviceTokenResponse
from ..models.akuity_auth_v1_get_oidc_provider_details_response import AkuityAuthV1GetOidcProviderDetailsResponse
from ..server.server import Server


class AuthService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthServiceWithRawResponse(client, server, auth)

    def auth_service_get_device_code(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityAuthV1GetDeviceCodeResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.auth_service_get_device_code(request_options=request_options))

    def auth_service_get_device_token(
        self,
        body: AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityAuthV1GetDeviceTokenResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.auth_service_get_device_token(body, request_options=request_options))

    def auth_service_get_oidc_provider_details(
        self, *, discovery_url: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityAuthV1GetOidcProviderDetailsResponse:
        """Send a ``GET`` request.

        Args:
            discovery_url: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.auth_service_get_oidc_provider_details(
                discovery_url=discovery_url, request_options=request_options
            ),
        )

    def auth_service_refresh_access_token(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.auth_service_refresh_access_token(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AuthServiceWithRawResponse:
        return self._with_raw_response


class AsyncAuthService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthServiceWithRawResponse(client, server, auth)

    async def auth_service_get_device_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityAuthV1GetDeviceCodeResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.auth_service_get_device_code(request_options=request_options))

    async def auth_service_get_device_token(
        self,
        body: AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityAuthV1GetDeviceTokenResponse:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.auth_service_get_device_token(body, request_options=request_options)
        )

    async def auth_service_get_oidc_provider_details(
        self, *, discovery_url: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityAuthV1GetOidcProviderDetailsResponse:
        """Send a ``GET`` request.

        Args:
            discovery_url: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.auth_service_get_oidc_provider_details(
                discovery_url=discovery_url, request_options=request_options
            ),
        )

    async def auth_service_refresh_access_token(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.auth_service_refresh_access_token(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAuthServiceWithRawResponse:
        return self._with_raw_response


class AuthServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def auth_service_get_device_code(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityAuthV1GetDeviceCodeResponse, AuthServiceGetDeviceCodeErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/auth/device-code"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityAuthV1GetDeviceCodeResponse],
            error_mapper=auth_service_get_device_code_error_mapper,
            request_options=request_options,
        )

    def auth_service_get_device_token(
        self,
        body: AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityAuthV1GetDeviceTokenResponse, AuthServiceGetDeviceTokenErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/auth/device-token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityAuthV1GetDeviceTokenResponse],
            error_mapper=auth_service_get_device_token_error_mapper,
            request_options=request_options,
        )

    def auth_service_get_oidc_provider_details(
        self, *, discovery_url: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityAuthV1GetOidcProviderDetailsResponse, AuthServiceGetOidcProviderDetailsErrorBody]:
        """Send a ``GET`` request.

        Args:
            discovery_url: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/oidc/provider-details"),
            query_params=[param[str | None]("discoveryUrl", discovery_url)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityAuthV1GetOidcProviderDetailsResponse],
            error_mapper=auth_service_get_oidc_provider_details_error_mapper,
            request_options=request_options,
        )

    def auth_service_refresh_access_token(
        self, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], AuthServiceRefreshAccessTokenErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/auth/refresh-token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=auth_service_refresh_access_token_error_mapper,
            request_options=request_options,
        )


class AsyncAuthServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def auth_service_get_device_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityAuthV1GetDeviceCodeResponse, AuthServiceGetDeviceCodeErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/auth/device-code"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityAuthV1GetDeviceCodeResponse],
            error_mapper=auth_service_get_device_code_error_mapper,
            request_options=request_options,
        )

    async def auth_service_get_device_token(
        self,
        body: AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityAuthV1GetDeviceTokenResponse, AuthServiceGetDeviceTokenErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/auth/device-token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityAuthV1GetDeviceTokenRequest | AkuityAuthV1GetDeviceTokenRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityAuthV1GetDeviceTokenResponse],
            error_mapper=auth_service_get_device_token_error_mapper,
            request_options=request_options,
        )

    async def auth_service_get_oidc_provider_details(
        self, *, discovery_url: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityAuthV1GetOidcProviderDetailsResponse, AuthServiceGetOidcProviderDetailsErrorBody]:
        """Send a ``GET`` request.

        Args:
            discovery_url: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/oidc/provider-details"),
            query_params=[param[str | None]("discoveryUrl", discovery_url)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityAuthV1GetOidcProviderDetailsResponse],
            error_mapper=auth_service_get_oidc_provider_details_error_mapper,
            request_options=request_options,
        )

    async def auth_service_refresh_access_token(
        self, body: dict[str, Any], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], AuthServiceRefreshAccessTokenErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/auth/refresh-token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=auth_service_refresh_access_token_error_mapper,
            request_options=request_options,
        )
