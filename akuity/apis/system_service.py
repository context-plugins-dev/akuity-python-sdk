from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    unwrap,
)
from ..errors.system_service_get_agent_version_error import (
    SystemServiceGetAgentVersionErrorBody,
    system_service_get_agent_version_error_mapper,
)
from ..errors.system_service_get_announcement_error import (
    SystemServiceGetAnnouncementErrorBody,
    system_service_get_announcement_error_mapper,
)
from ..errors.system_service_get_argo_cd_agent_size_spec_error import (
    SystemServiceGetArgoCdAgentSizeSpecErrorBody,
    system_service_get_argo_cd_agent_size_spec_error_mapper,
)
from ..errors.system_service_get_kargo_agent_size_spec_error import (
    SystemServiceGetKargoAgentSizeSpecErrorBody,
    system_service_get_kargo_agent_size_spec_error_mapper,
)
from ..errors.system_service_get_settings_error import (
    SystemServiceGetSettingsErrorBody,
    system_service_get_settings_error_mapper,
)
from ..errors.system_service_get_status_error import (
    SystemServiceGetStatusErrorBody,
    system_service_get_status_error_mapper,
)
from ..errors.system_service_get_version_error import (
    SystemServiceGetVersionErrorBody,
    system_service_get_version_error_mapper,
)
from ..errors.system_service_list_agent_versions_error import (
    SystemServiceListAgentVersionsErrorBody,
    system_service_list_agent_versions_error_mapper,
)
from ..errors.system_service_list_argo_cd_extensions_error import (
    SystemServiceListArgoCdExtensionsErrorBody,
    system_service_list_argo_cd_extensions_error_mapper,
)
from ..errors.system_service_list_argo_cd_image_upadter_versions_error import (
    SystemServiceListArgoCdImageUpadterVersionsErrorBody,
    system_service_list_argo_cd_image_upadter_versions_error_mapper,
)
from ..errors.system_service_list_argo_cd_versions_error import (
    SystemServiceListArgoCdVersionsErrorBody,
    system_service_list_argo_cd_versions_error_mapper,
)
from ..errors.system_service_list_kargo_versions_error import (
    SystemServiceListKargoVersionsErrorBody,
    system_service_list_kargo_versions_error_mapper,
)
from ..errors.system_service_list_valid_email_events_error import (
    SystemServiceListValidEmailEventsErrorBody,
    system_service_list_valid_email_events_error_mapper,
)
from ..errors.system_service_list_valid_webhook_events_error import (
    SystemServiceListValidWebhookEventsErrorBody,
    system_service_list_valid_webhook_events_error_mapper,
)
from ..models.akuity_system_v1_get_agent_version_response import AkuitySystemV1GetAgentVersionResponse
from ..models.akuity_system_v1_get_announcement_response import AkuitySystemV1GetAnnouncementResponse
from ..models.akuity_system_v1_get_argo_cd_agent_size_spec_response import AkuitySystemV1GetArgoCdAgentSizeSpecResponse
from ..models.akuity_system_v1_get_kargo_agent_size_spec_response import AkuitySystemV1GetKargoAgentSizeSpecResponse
from ..models.akuity_system_v1_get_settings_response import AkuitySystemV1GetSettingsResponse
from ..models.akuity_system_v1_get_status_response import AkuitySystemV1GetStatusResponse
from ..models.akuity_system_v1_get_version_response import AkuitySystemV1GetVersionResponse
from ..models.akuity_system_v1_list_agent_versions_response import AkuitySystemV1ListAgentVersionsResponse
from ..models.akuity_system_v1_list_argo_cd_extensions_response import AkuitySystemV1ListArgoCdExtensionsResponse
from ..models.akuity_system_v1_list_argo_cd_image_upadter_versions_response import (
    AkuitySystemV1ListArgoCdImageUpadterVersionsResponse,
)
from ..models.akuity_system_v1_list_argo_cd_versions_response import AkuitySystemV1ListArgoCdVersionsResponse
from ..models.akuity_system_v1_list_kargo_versions_response import AkuitySystemV1ListKargoVersionsResponse
from ..models.akuity_system_v1_list_valid_email_events_response import AkuitySystemV1ListValidEmailEventsResponse
from ..models.akuity_system_v1_list_valid_webhook_events_response import AkuitySystemV1ListValidWebhookEventsResponse
from ..server.server import Server


class SystemService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SystemServiceWithRawResponse(client, server, auth)

    def system_service_get_agent_version(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetAgentVersionResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_get_agent_version(request_options=request_options))

    def system_service_get_announcement(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetAnnouncementResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_get_announcement(request_options=request_options))

    def system_service_get_argo_cd_agent_size_spec(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetArgoCdAgentSizeSpecResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.system_service_get_argo_cd_agent_size_spec(request_options=request_options)
        )

    def system_service_get_kargo_agent_size_spec(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetKargoAgentSizeSpecResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_get_kargo_agent_size_spec(request_options=request_options))

    def system_service_get_settings(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetSettingsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_get_settings(request_options=request_options))

    def system_service_get_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetStatusResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_get_status(request_options=request_options))

    def system_service_get_version(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetVersionResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_get_version(request_options=request_options))

    def system_service_list_agent_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListAgentVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_list_agent_versions(request_options=request_options))

    def system_service_list_argo_cd_extensions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListArgoCdExtensionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_list_argo_cd_extensions(request_options=request_options))

    def system_service_list_argo_cd_image_upadter_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListArgoCdImageUpadterVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.system_service_list_argo_cd_image_upadter_versions(request_options=request_options)
        )

    def system_service_list_argo_cd_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListArgoCdVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_list_argo_cd_versions(request_options=request_options))

    def system_service_list_kargo_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListKargoVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_list_kargo_versions(request_options=request_options))

    def system_service_list_valid_email_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListValidEmailEventsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_list_valid_email_events(request_options=request_options))

    def system_service_list_valid_webhook_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListValidWebhookEventsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.system_service_list_valid_webhook_events(request_options=request_options))

    @property
    def with_raw_response(self) -> SystemServiceWithRawResponse:
        return self._with_raw_response


class AsyncSystemService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSystemServiceWithRawResponse(client, server, auth)

    async def system_service_get_agent_version(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetAgentVersionResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_get_agent_version(request_options=request_options))

    async def system_service_get_announcement(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetAnnouncementResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_get_announcement(request_options=request_options))

    async def system_service_get_argo_cd_agent_size_spec(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetArgoCdAgentSizeSpecResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_get_argo_cd_agent_size_spec(request_options=request_options)
        )

    async def system_service_get_kargo_agent_size_spec(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetKargoAgentSizeSpecResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_get_kargo_agent_size_spec(request_options=request_options)
        )

    async def system_service_get_settings(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetSettingsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_get_settings(request_options=request_options))

    async def system_service_get_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetStatusResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_get_status(request_options=request_options))

    async def system_service_get_version(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1GetVersionResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_get_version(request_options=request_options))

    async def system_service_list_agent_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListAgentVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_list_agent_versions(request_options=request_options))

    async def system_service_list_argo_cd_extensions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListArgoCdExtensionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_list_argo_cd_extensions(request_options=request_options)
        )

    async def system_service_list_argo_cd_image_upadter_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListArgoCdImageUpadterVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_list_argo_cd_image_upadter_versions(
                request_options=request_options
            ),
        )

    async def system_service_list_argo_cd_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListArgoCdVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_list_argo_cd_versions(request_options=request_options)
        )

    async def system_service_list_kargo_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListKargoVersionsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(await self._with_raw_response.system_service_list_kargo_versions(request_options=request_options))

    async def system_service_list_valid_email_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListValidEmailEventsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_list_valid_email_events(request_options=request_options)
        )

    async def system_service_list_valid_webhook_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuitySystemV1ListValidWebhookEventsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.system_service_list_valid_webhook_events(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSystemServiceWithRawResponse:
        return self._with_raw_response


class SystemServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def system_service_get_agent_version(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetAgentVersionResponse, SystemServiceGetAgentVersionErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/agent/version"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetAgentVersionResponse],
            error_mapper=system_service_get_agent_version_error_mapper,
            request_options=request_options,
        )

    def system_service_get_announcement(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetAnnouncementResponse, SystemServiceGetAnnouncementErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/announcement"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetAnnouncementResponse],
            error_mapper=system_service_get_announcement_error_mapper,
            request_options=request_options,
        )

    def system_service_get_argo_cd_agent_size_spec(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetArgoCdAgentSizeSpecResponse, SystemServiceGetArgoCdAgentSizeSpecErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/cd/agent-size-spec"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetArgoCdAgentSizeSpecResponse],
            error_mapper=system_service_get_argo_cd_agent_size_spec_error_mapper,
            request_options=request_options,
        )

    def system_service_get_kargo_agent_size_spec(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetKargoAgentSizeSpecResponse, SystemServiceGetKargoAgentSizeSpecErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/kargo/agent-size-spec"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetKargoAgentSizeSpecResponse],
            error_mapper=system_service_get_kargo_agent_size_spec_error_mapper,
            request_options=request_options,
        )

    def system_service_get_settings(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetSettingsResponse, SystemServiceGetSettingsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/settings"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetSettingsResponse],
            error_mapper=system_service_get_settings_error_mapper,
            request_options=request_options,
        )

    def system_service_get_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetStatusResponse, SystemServiceGetStatusErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/status"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetStatusResponse],
            error_mapper=system_service_get_status_error_mapper,
            request_options=request_options,
        )

    def system_service_get_version(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetVersionResponse, SystemServiceGetVersionErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/version"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1GetVersionResponse],
            error_mapper=system_service_get_version_error_mapper,
            request_options=request_options,
        )

    def system_service_list_agent_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListAgentVersionsResponse, SystemServiceListAgentVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/agent/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListAgentVersionsResponse],
            error_mapper=system_service_list_agent_versions_error_mapper,
            request_options=request_options,
        )

    def system_service_list_argo_cd_extensions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListArgoCdExtensionsResponse, SystemServiceListArgoCdExtensionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/cd/extensions"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListArgoCdExtensionsResponse],
            error_mapper=system_service_list_argo_cd_extensions_error_mapper,
            request_options=request_options,
        )

    def system_service_list_argo_cd_image_upadter_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuitySystemV1ListArgoCdImageUpadterVersionsResponse, SystemServiceListArgoCdImageUpadterVersionsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/image-updater/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListArgoCdImageUpadterVersionsResponse],
            error_mapper=system_service_list_argo_cd_image_upadter_versions_error_mapper,
            request_options=request_options,
        )

    def system_service_list_argo_cd_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListArgoCdVersionsResponse, SystemServiceListArgoCdVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/cd/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListArgoCdVersionsResponse],
            error_mapper=system_service_list_argo_cd_versions_error_mapper,
            request_options=request_options,
        )

    def system_service_list_kargo_versions(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListKargoVersionsResponse, SystemServiceListKargoVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/kargo/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListKargoVersionsResponse],
            error_mapper=system_service_list_kargo_versions_error_mapper,
            request_options=request_options,
        )

    def system_service_list_valid_email_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListValidEmailEventsResponse, SystemServiceListValidEmailEventsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/email/valid-events"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListValidEmailEventsResponse],
            error_mapper=system_service_list_valid_email_events_error_mapper,
            request_options=request_options,
        )

    def system_service_list_valid_webhook_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListValidWebhookEventsResponse, SystemServiceListValidWebhookEventsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/webhook/valid-events"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuitySystemV1ListValidWebhookEventsResponse],
            error_mapper=system_service_list_valid_webhook_events_error_mapper,
            request_options=request_options,
        )


class AsyncSystemServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def system_service_get_agent_version(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetAgentVersionResponse, SystemServiceGetAgentVersionErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/agent/version"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetAgentVersionResponse],
            error_mapper=system_service_get_agent_version_error_mapper,
            request_options=request_options,
        )

    async def system_service_get_announcement(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetAnnouncementResponse, SystemServiceGetAnnouncementErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/announcement"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetAnnouncementResponse],
            error_mapper=system_service_get_announcement_error_mapper,
            request_options=request_options,
        )

    async def system_service_get_argo_cd_agent_size_spec(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetArgoCdAgentSizeSpecResponse, SystemServiceGetArgoCdAgentSizeSpecErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/cd/agent-size-spec"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetArgoCdAgentSizeSpecResponse],
            error_mapper=system_service_get_argo_cd_agent_size_spec_error_mapper,
            request_options=request_options,
        )

    async def system_service_get_kargo_agent_size_spec(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetKargoAgentSizeSpecResponse, SystemServiceGetKargoAgentSizeSpecErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/kargo/agent-size-spec"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetKargoAgentSizeSpecResponse],
            error_mapper=system_service_get_kargo_agent_size_spec_error_mapper,
            request_options=request_options,
        )

    async def system_service_get_settings(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetSettingsResponse, SystemServiceGetSettingsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/settings"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetSettingsResponse],
            error_mapper=system_service_get_settings_error_mapper,
            request_options=request_options,
        )

    async def system_service_get_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetStatusResponse, SystemServiceGetStatusErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/status"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetStatusResponse],
            error_mapper=system_service_get_status_error_mapper,
            request_options=request_options,
        )

    async def system_service_get_version(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1GetVersionResponse, SystemServiceGetVersionErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/version"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1GetVersionResponse],
            error_mapper=system_service_get_version_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_agent_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListAgentVersionsResponse, SystemServiceListAgentVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/agent/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListAgentVersionsResponse],
            error_mapper=system_service_list_agent_versions_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_argo_cd_extensions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListArgoCdExtensionsResponse, SystemServiceListArgoCdExtensionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/cd/extensions"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListArgoCdExtensionsResponse],
            error_mapper=system_service_list_argo_cd_extensions_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_argo_cd_image_upadter_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        AkuitySystemV1ListArgoCdImageUpadterVersionsResponse, SystemServiceListArgoCdImageUpadterVersionsErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/image-updater/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListArgoCdImageUpadterVersionsResponse],
            error_mapper=system_service_list_argo_cd_image_upadter_versions_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_argo_cd_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListArgoCdVersionsResponse, SystemServiceListArgoCdVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/cd/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListArgoCdVersionsResponse],
            error_mapper=system_service_list_argo_cd_versions_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_kargo_versions(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListKargoVersionsResponse, SystemServiceListKargoVersionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/kargo/versions"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListKargoVersionsResponse],
            error_mapper=system_service_list_kargo_versions_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_valid_email_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListValidEmailEventsResponse, SystemServiceListValidEmailEventsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/email/valid-events"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListValidEmailEventsResponse],
            error_mapper=system_service_list_valid_email_events_error_mapper,
            request_options=request_options,
        )

    async def system_service_list_valid_webhook_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuitySystemV1ListValidWebhookEventsResponse, SystemServiceListValidWebhookEventsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/system/webhook/valid-events"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuitySystemV1ListValidWebhookEventsResponse],
            error_mapper=system_service_list_valid_webhook_events_error_mapper,
            request_options=request_options,
        )
