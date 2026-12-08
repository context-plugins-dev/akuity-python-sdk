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
from ..errors.custom_role_service_create_custom_role_error import (
    CustomRoleServiceCreateCustomRoleErrorBody,
    custom_role_service_create_custom_role_error_mapper,
)
from ..errors.custom_role_service_delete_custom_role_error import (
    CustomRoleServiceDeleteCustomRoleErrorBody,
    custom_role_service_delete_custom_role_error_mapper,
)
from ..errors.custom_role_service_get_custom_role_error import (
    CustomRoleServiceGetCustomRoleErrorBody,
    custom_role_service_get_custom_role_error_mapper,
)
from ..errors.custom_role_service_list_custom_roles_error import (
    CustomRoleServiceListCustomRolesErrorBody,
    custom_role_service_list_custom_roles_error_mapper,
)
from ..errors.custom_role_service_update_custom_role_error import (
    CustomRoleServiceUpdateCustomRoleErrorBody,
    custom_role_service_update_custom_role_error_mapper,
)
from ..models.akuity_customrole_v1_create_custom_role_request import (
    AkuityCustomroleV1CreateCustomRoleRequest,
    AkuityCustomroleV1CreateCustomRoleRequestDict,
)
from ..models.akuity_customrole_v1_create_custom_role_response import AkuityCustomroleV1CreateCustomRoleResponse
from ..models.akuity_customrole_v1_get_custom_role_response import AkuityCustomroleV1GetCustomRoleResponse
from ..models.akuity_customrole_v1_list_custom_roles_response import AkuityCustomroleV1ListCustomRolesResponse
from ..models.akuity_customrole_v1_update_custom_role_request import (
    AkuityCustomroleV1UpdateCustomRoleRequest,
    AkuityCustomroleV1UpdateCustomRoleRequestDict,
)
from ..models.akuity_customrole_v1_update_custom_role_response import AkuityCustomroleV1UpdateCustomRoleResponse
from ..server.server import Server


class CustomRoleService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomRoleServiceWithRawResponse(client, server, auth)

    def custom_role_service_create_custom_role(
        self,
        body: AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityCustomroleV1CreateCustomRoleResponse:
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
            self._with_raw_response.custom_role_service_create_custom_role(body, request_options=request_options)
        )

    def custom_role_service_delete_custom_role(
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
        return unwrap(
            self._with_raw_response.custom_role_service_delete_custom_role(id_, request_options=request_options)
        )

    def custom_role_service_get_custom_role(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityCustomroleV1GetCustomRoleResponse:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.custom_role_service_get_custom_role(id_, request_options=request_options))

    def custom_role_service_list_custom_roles(
        self, *, organization_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityCustomroleV1ListCustomRolesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.custom_role_service_list_custom_roles(
                organization_id=organization_id, request_options=request_options
            ),
        )

    def custom_role_service_update_custom_role(
        self,
        id_: str,
        body: AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityCustomroleV1UpdateCustomRoleResponse:
        """Send a ``PATCH`` request.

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
            self._with_raw_response.custom_role_service_update_custom_role(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CustomRoleServiceWithRawResponse:
        return self._with_raw_response


class AsyncCustomRoleService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomRoleServiceWithRawResponse(client, server, auth)

    async def custom_role_service_create_custom_role(
        self,
        body: AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityCustomroleV1CreateCustomRoleResponse:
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
            await self._with_raw_response.custom_role_service_create_custom_role(body, request_options=request_options)
        )

    async def custom_role_service_delete_custom_role(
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
            await self._with_raw_response.custom_role_service_delete_custom_role(id_, request_options=request_options)
        )

    async def custom_role_service_get_custom_role(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityCustomroleV1GetCustomRoleResponse:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.custom_role_service_get_custom_role(id_, request_options=request_options)
        )

    async def custom_role_service_list_custom_roles(
        self, *, organization_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityCustomroleV1ListCustomRolesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.custom_role_service_list_custom_roles(
                organization_id=organization_id, request_options=request_options
            ),
        )

    async def custom_role_service_update_custom_role(
        self,
        id_: str,
        body: AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityCustomroleV1UpdateCustomRoleResponse:
        """Send a ``PATCH`` request.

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
            await self._with_raw_response.custom_role_service_update_custom_role(
                id_, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomRoleServiceWithRawResponse:
        return self._with_raw_response


class CustomRoleServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def custom_role_service_create_custom_role(
        self,
        body: AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityCustomroleV1CreateCustomRoleResponse, CustomRoleServiceCreateCustomRoleErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/customroles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityCustomroleV1CreateCustomRoleResponse],
            error_mapper=custom_role_service_create_custom_role_error_mapper,
            request_options=request_options,
        )

    def custom_role_service_delete_custom_role(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CustomRoleServiceDeleteCustomRoleErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/customroles/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=custom_role_service_delete_custom_role_error_mapper,
            request_options=request_options,
        )

    def custom_role_service_get_custom_role(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityCustomroleV1GetCustomRoleResponse, CustomRoleServiceGetCustomRoleErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/customroles/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityCustomroleV1GetCustomRoleResponse],
            error_mapper=custom_role_service_get_custom_role_error_mapper,
            request_options=request_options,
        )

    def custom_role_service_list_custom_roles(
        self, *, organization_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityCustomroleV1ListCustomRolesResponse, CustomRoleServiceListCustomRolesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/customroles"),
            query_params=[param[str | None]("organizationId", organization_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityCustomroleV1ListCustomRolesResponse],
            error_mapper=custom_role_service_list_custom_roles_error_mapper,
            request_options=request_options,
        )

    def custom_role_service_update_custom_role(
        self,
        id_: str,
        body: AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityCustomroleV1UpdateCustomRoleResponse, CustomRoleServiceUpdateCustomRoleErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/customroles/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityCustomroleV1UpdateCustomRoleResponse],
            error_mapper=custom_role_service_update_custom_role_error_mapper,
            request_options=request_options,
        )


class AsyncCustomRoleServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def custom_role_service_create_custom_role(
        self,
        body: AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityCustomroleV1CreateCustomRoleResponse, CustomRoleServiceCreateCustomRoleErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/customroles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityCustomroleV1CreateCustomRoleRequest | AkuityCustomroleV1CreateCustomRoleRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityCustomroleV1CreateCustomRoleResponse],
            error_mapper=custom_role_service_create_custom_role_error_mapper,
            request_options=request_options,
        )

    async def custom_role_service_delete_custom_role(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CustomRoleServiceDeleteCustomRoleErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/customroles/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=custom_role_service_delete_custom_role_error_mapper,
            request_options=request_options,
        )

    async def custom_role_service_get_custom_role(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityCustomroleV1GetCustomRoleResponse, CustomRoleServiceGetCustomRoleErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/customroles/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityCustomroleV1GetCustomRoleResponse],
            error_mapper=custom_role_service_get_custom_role_error_mapper,
            request_options=request_options,
        )

    async def custom_role_service_list_custom_roles(
        self, *, organization_id: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityCustomroleV1ListCustomRolesResponse, CustomRoleServiceListCustomRolesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/customroles"),
            query_params=[param[str | None]("organizationId", organization_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityCustomroleV1ListCustomRolesResponse],
            error_mapper=custom_role_service_list_custom_roles_error_mapper,
            request_options=request_options,
        )

    async def custom_role_service_update_custom_role(
        self,
        id_: str,
        body: AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityCustomroleV1UpdateCustomRoleResponse, CustomRoleServiceUpdateCustomRoleErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/customroles/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityCustomroleV1UpdateCustomRoleRequest | AkuityCustomroleV1UpdateCustomRoleRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityCustomroleV1UpdateCustomRoleResponse],
            error_mapper=custom_role_service_update_custom_role_error_mapper,
            request_options=request_options,
        )
