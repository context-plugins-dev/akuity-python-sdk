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
from ..errors.api_key_service_delete_api_key_error import (
    ApiKeyServiceDeleteApiKeyErrorBody,
    api_key_service_delete_api_key_error_mapper,
)
from ..errors.api_key_service_delete_workspace_api_key_error import (
    ApiKeyServiceDeleteWorkspaceApiKeyErrorBody,
    api_key_service_delete_workspace_api_key_error_mapper,
)
from ..errors.api_key_service_get_api_key_error import (
    ApiKeyServiceGetApiKeyErrorBody,
    api_key_service_get_api_key_error_mapper,
)
from ..errors.api_key_service_get_workspace_api_key_error import (
    ApiKeyServiceGetWorkspaceApiKeyErrorBody,
    api_key_service_get_workspace_api_key_error_mapper,
)
from ..errors.api_key_service_regenerate_api_key_secret_error import (
    ApiKeyServiceRegenerateApiKeySecretErrorBody,
    api_key_service_regenerate_api_key_secret_error_mapper,
)
from ..errors.api_key_service_regenerate_workspace_api_key_secret_error import (
    ApiKeyServiceRegenerateWorkspaceApiKeySecretErrorBody,
    api_key_service_regenerate_workspace_api_key_secret_error_mapper,
)
from ..models.akuity_apikey_v1_get_api_key_response import AkuityApikeyV1GetApiKeyResponse
from ..models.akuity_apikey_v1_get_workspace_api_key_response import AkuityApikeyV1GetWorkspaceApiKeyResponse
from ..models.akuity_apikey_v1_regenerate_api_key_secret_request import (
    AkuityApikeyV1RegenerateApiKeySecretRequest,
    AkuityApikeyV1RegenerateApiKeySecretRequestDict,
)
from ..models.akuity_apikey_v1_regenerate_api_key_secret_response import AkuityApikeyV1RegenerateApiKeySecretResponse
from ..models.akuity_apikey_v1_regenerate_workspace_api_key_secret_request import (
    AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest,
    AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict,
)
from ..models.akuity_apikey_v1_regenerate_workspace_api_key_secret_response import (
    AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse,
)
from ..server.server import Server


class ApiKeyService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApiKeyServiceWithRawResponse(client, server, auth)

    def api_key_service_delete_api_key(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.api_key_service_delete_api_key(id_, request_options=request_options))

    def api_key_service_delete_workspace_api_key(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.api_key_service_delete_workspace_api_key(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def api_key_service_get_api_key(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityApikeyV1GetApiKeyResponse:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.api_key_service_get_api_key(id_, request_options=request_options))

    def api_key_service_get_workspace_api_key(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityApikeyV1GetWorkspaceApiKeyResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.api_key_service_get_workspace_api_key(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def api_key_service_regenerate_api_key_secret(
        self,
        id_: str,
        body: AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityApikeyV1RegenerateApiKeySecretResponse:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.api_key_service_regenerate_api_key_secret(
                id_, body, request_options=request_options
            ),
        )

    def api_key_service_regenerate_workspace_api_key_secret(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest
            | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.api_key_service_regenerate_workspace_api_key_secret(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ApiKeyServiceWithRawResponse:
        return self._with_raw_response


class AsyncApiKeyService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApiKeyServiceWithRawResponse(client, server, auth)

    async def api_key_service_delete_api_key(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.api_key_service_delete_api_key(id_, request_options=request_options)
        )

    async def api_key_service_delete_workspace_api_key(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.api_key_service_delete_workspace_api_key(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def api_key_service_get_api_key(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityApikeyV1GetApiKeyResponse:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.api_key_service_get_api_key(id_, request_options=request_options))

    async def api_key_service_get_workspace_api_key(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityApikeyV1GetWorkspaceApiKeyResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.api_key_service_get_workspace_api_key(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def api_key_service_regenerate_api_key_secret(
        self,
        id_: str,
        body: AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityApikeyV1RegenerateApiKeySecretResponse:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.api_key_service_regenerate_api_key_secret(
                id_, body, request_options=request_options
            ),
        )

    async def api_key_service_regenerate_workspace_api_key_secret(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest
            | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.api_key_service_regenerate_workspace_api_key_secret(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApiKeyServiceWithRawResponse:
        return self._with_raw_response


class ApiKeyServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def api_key_service_delete_api_key(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ApiKeyServiceDeleteApiKeyErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/apikeys/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=api_key_service_delete_api_key_error_mapper,
            request_options=request_options,
        )

    def api_key_service_delete_workspace_api_key(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ApiKeyServiceDeleteWorkspaceApiKeyErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=api_key_service_delete_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    def api_key_service_get_api_key(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityApikeyV1GetApiKeyResponse, ApiKeyServiceGetApiKeyErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/apikeys/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityApikeyV1GetApiKeyResponse],
            error_mapper=api_key_service_get_api_key_error_mapper,
            request_options=request_options,
        )

    def api_key_service_get_workspace_api_key(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityApikeyV1GetWorkspaceApiKeyResponse, ApiKeyServiceGetWorkspaceApiKeyErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityApikeyV1GetWorkspaceApiKeyResponse],
            error_mapper=api_key_service_get_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    def api_key_service_regenerate_api_key_secret(
        self,
        id_: str,
        body: AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityApikeyV1RegenerateApiKeySecretResponse, ApiKeyServiceRegenerateApiKeySecretErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/apikeys/{id}/regenerate"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityApikeyV1RegenerateApiKeySecretResponse],
            error_mapper=api_key_service_regenerate_api_key_secret_error_mapper,
            request_options=request_options,
        )

    def api_key_service_regenerate_workspace_api_key_secret(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest
            | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse, ApiKeyServiceRegenerateWorkspaceApiKeySecretErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}/regenerate"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest
                    | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse],
            error_mapper=api_key_service_regenerate_workspace_api_key_secret_error_mapper,
            request_options=request_options,
        )


class AsyncApiKeyServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def api_key_service_delete_api_key(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ApiKeyServiceDeleteApiKeyErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/apikeys/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=api_key_service_delete_api_key_error_mapper,
            request_options=request_options,
        )

    async def api_key_service_delete_workspace_api_key(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ApiKeyServiceDeleteWorkspaceApiKeyErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=api_key_service_delete_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    async def api_key_service_get_api_key(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityApikeyV1GetApiKeyResponse, ApiKeyServiceGetApiKeyErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/apikeys/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityApikeyV1GetApiKeyResponse],
            error_mapper=api_key_service_get_api_key_error_mapper,
            request_options=request_options,
        )

    async def api_key_service_get_workspace_api_key(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityApikeyV1GetWorkspaceApiKeyResponse, ApiKeyServiceGetWorkspaceApiKeyErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityApikeyV1GetWorkspaceApiKeyResponse],
            error_mapper=api_key_service_get_workspace_api_key_error_mapper,
            request_options=request_options,
        )

    async def api_key_service_regenerate_api_key_secret(
        self,
        id_: str,
        body: AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityApikeyV1RegenerateApiKeySecretResponse, ApiKeyServiceRegenerateApiKeySecretErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/apikeys/{id}/regenerate"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityApikeyV1RegenerateApiKeySecretRequest | AkuityApikeyV1RegenerateApiKeySecretRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityApikeyV1RegenerateApiKeySecretResponse],
            error_mapper=api_key_service_regenerate_api_key_secret_error_mapper,
            request_options=request_options,
        )

    async def api_key_service_regenerate_workspace_api_key_secret(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: (
            AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest
            | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse, ApiKeyServiceRegenerateWorkspaceApiKeySecretErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/organizations/{organization_id}/workspaces/{workspace_id}/apikeys/{id}/regenerate"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequest
                    | AkuityApikeyV1RegenerateWorkspaceApiKeySecretRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityApikeyV1RegenerateWorkspaceApiKeySecretResponse],
            error_mapper=api_key_service_regenerate_workspace_api_key_secret_error_mapper,
            request_options=request_options,
        )
