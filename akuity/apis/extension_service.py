from __future__ import annotations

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
from ..errors.extension_service_get_extension_settings_error import (
    ExtensionServiceGetExtensionSettingsErrorBody,
    extension_service_get_extension_settings_error_mapper,
)
from ..errors.extension_service_get_kargo_analysis_logs_error import (
    ExtensionServiceGetKargoAnalysisLogsErrorBody,
    extension_service_get_kargo_analysis_logs_error_mapper,
)
from ..errors.extension_service_get_sync_operations_events_for_application_error import (
    ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody,
    extension_service_get_sync_operations_events_for_application_error_mapper,
)
from ..errors.extension_service_get_sync_operations_stats_for_application_error import (
    ExtensionServiceGetSyncOperationsStatsForApplicationErrorBody,
    extension_service_get_sync_operations_stats_for_application_error_mapper,
)
from ..errors.extension_service_list_audit_record_for_application_error import (
    ExtensionServiceListAuditRecordForApplicationErrorBody,
    extension_service_list_audit_record_for_application_error_mapper,
)
from ..errors.extension_service_list_audit_record_for_kargo_projects_error import (
    ExtensionServiceListAuditRecordForKargoProjectsErrorBody,
    extension_service_list_audit_record_for_kargo_projects_error_mapper,
)
from ..models.akuity_extension_v1_get_extension_settings_response import AkuityExtensionV1GetExtensionSettingsResponse
from ..models.akuity_extension_v1_get_sync_operations_events_for_application_request import (
    AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest,
    AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict,
)
from ..models.akuity_extension_v1_get_sync_operations_events_for_application_response import (
    AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse,
)
from ..models.akuity_extension_v1_get_sync_operations_stats_for_application_request import (
    AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest,
    AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict,
)
from ..models.akuity_extension_v1_get_sync_operations_stats_for_application_response import (
    AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse,
)
from ..models.akuity_extension_v1_list_audit_record_for_application_request import (
    AkuityExtensionV1ListAuditRecordForApplicationRequest,
    AkuityExtensionV1ListAuditRecordForApplicationRequestDict,
)
from ..models.akuity_extension_v1_list_audit_record_for_application_response import (
    AkuityExtensionV1ListAuditRecordForApplicationResponse,
)
from ..models.akuity_extension_v1_list_audit_record_for_kargo_projects_request import (
    AkuityExtensionV1ListAuditRecordForKargoProjectsRequest,
    AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict,
)
from ..models.akuity_extension_v1_list_audit_record_for_kargo_projects_response import (
    AkuityExtensionV1ListAuditRecordForKargoProjectsResponse,
)
from ..server.server import Server


class ExtensionService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExtensionServiceWithRawResponse(client, server, auth)

    def extension_service_get_extension_settings(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityExtensionV1GetExtensionSettingsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(self._with_raw_response.extension_service_get_extension_settings(request_options=request_options))

    def extension_service_get_kargo_analysis_logs(
        self,
        project_name: str,
        analysis_run: str,
        shard: str,
        job_namespace: str,
        job_name: str,
        container_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            project_name: Value sent with the request.
            analysis_run: Value sent with the request.
            shard: Value sent with the request.
            job_namespace: Value sent with the request.
            job_name: Value sent with the request.
            container_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.extension_service_get_kargo_analysis_logs(
                project_name,
                analysis_run,
                shard,
                job_namespace,
                job_name,
                container_name,
                request_options=request_options,
            ),
        )

    def extension_service_get_sync_operations_events_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse:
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
            self._with_raw_response.extension_service_get_sync_operations_events_for_application(
                body, request_options=request_options
            ),
        )

    def extension_service_get_sync_operations_stats_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse:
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
            self._with_raw_response.extension_service_get_sync_operations_stats_for_application(
                body, request_options=request_options
            ),
        )

    def extension_service_list_audit_record_for_application(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForApplicationRequest
            | AkuityExtensionV1ListAuditRecordForApplicationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1ListAuditRecordForApplicationResponse:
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
            self._with_raw_response.extension_service_list_audit_record_for_application(
                body, request_options=request_options
            ),
        )

    def extension_service_list_audit_record_for_kargo_projects(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForKargoProjectsRequest
            | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1ListAuditRecordForKargoProjectsResponse:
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
            self._with_raw_response.extension_service_list_audit_record_for_kargo_projects(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ExtensionServiceWithRawResponse:
        return self._with_raw_response


class AsyncExtensionService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExtensionServiceWithRawResponse(client, server, auth)

    async def extension_service_get_extension_settings(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityExtensionV1GetExtensionSettingsResponse:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.extension_service_get_extension_settings(request_options=request_options)
        )

    async def extension_service_get_kargo_analysis_logs(
        self,
        project_name: str,
        analysis_run: str,
        shard: str,
        job_namespace: str,
        job_name: str,
        container_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            project_name: Value sent with the request.
            analysis_run: Value sent with the request.
            shard: Value sent with the request.
            job_namespace: Value sent with the request.
            job_name: Value sent with the request.
            container_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.extension_service_get_kargo_analysis_logs(
                project_name,
                analysis_run,
                shard,
                job_namespace,
                job_name,
                container_name,
                request_options=request_options,
            ),
        )

    async def extension_service_get_sync_operations_events_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse:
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
            await self._with_raw_response.extension_service_get_sync_operations_events_for_application(
                body, request_options=request_options
            ),
        )

    async def extension_service_get_sync_operations_stats_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse:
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
            await self._with_raw_response.extension_service_get_sync_operations_stats_for_application(
                body, request_options=request_options
            ),
        )

    async def extension_service_list_audit_record_for_application(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForApplicationRequest
            | AkuityExtensionV1ListAuditRecordForApplicationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1ListAuditRecordForApplicationResponse:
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
            await self._with_raw_response.extension_service_list_audit_record_for_application(
                body, request_options=request_options
            ),
        )

    async def extension_service_list_audit_record_for_kargo_projects(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForKargoProjectsRequest
            | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityExtensionV1ListAuditRecordForKargoProjectsResponse:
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
            await self._with_raw_response.extension_service_list_audit_record_for_kargo_projects(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncExtensionServiceWithRawResponse:
        return self._with_raw_response


class ExtensionServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def extension_service_get_extension_settings(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityExtensionV1GetExtensionSettingsResponse, ExtensionServiceGetExtensionSettingsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ext-api/v1/kargo/extensions/settings"),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityExtensionV1GetExtensionSettingsResponse],
            error_mapper=extension_service_get_extension_settings_error_mapper,
            request_options=request_options,
        )

    def extension_service_get_kargo_analysis_logs(
        self,
        project_name: str,
        analysis_run: str,
        shard: str,
        job_namespace: str,
        job_name: str,
        container_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ExtensionServiceGetKargoAnalysisLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            project_name: Value sent with the request.
            analysis_run: Value sent with the request.
            shard: Value sent with the request.
            job_namespace: Value sent with the request.
            job_name: Value sent with the request.
            container_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/kargo/extensions/logs/{project_name}/{analysis_run}/{shard}/{job_namespace}/{job_name}/{container_name}",
            ),
            path_params=[
                param[str]("project_name", project_name),
                param[str]("analysis_run", analysis_run),
                param[str]("shard", shard),
                param[str]("job_namespace", job_namespace),
                param[str]("job_name", job_name),
                param[str]("container_name", container_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[str],
            error_mapper=extension_service_get_kargo_analysis_logs_error_mapper,
            request_options=request_options,
        )

    def extension_service_get_sync_operations_events_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse,
        ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/argocd/extensions/sync-operations-events"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest
                    | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse],
            error_mapper=extension_service_get_sync_operations_events_for_application_error_mapper,
            request_options=request_options,
        )

    def extension_service_get_sync_operations_stats_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse,
        ExtensionServiceGetSyncOperationsStatsForApplicationErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/argocd/extensions/sync-operations-stats"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest
                    | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse],
            error_mapper=extension_service_get_sync_operations_stats_for_application_error_mapper,
            request_options=request_options,
        )

    def extension_service_list_audit_record_for_application(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForApplicationRequest
            | AkuityExtensionV1ListAuditRecordForApplicationRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1ListAuditRecordForApplicationResponse, ExtensionServiceListAuditRecordForApplicationErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/argocd/extensions/audit-records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1ListAuditRecordForApplicationRequest
                    | AkuityExtensionV1ListAuditRecordForApplicationRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityExtensionV1ListAuditRecordForApplicationResponse],
            error_mapper=extension_service_list_audit_record_for_application_error_mapper,
            request_options=request_options,
        )

    def extension_service_list_audit_record_for_kargo_projects(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForKargoProjectsRequest
            | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1ListAuditRecordForKargoProjectsResponse,
        ExtensionServiceListAuditRecordForKargoProjectsErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/kargo/extensions/audit-records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1ListAuditRecordForKargoProjectsRequest
                    | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityExtensionV1ListAuditRecordForKargoProjectsResponse],
            error_mapper=extension_service_list_audit_record_for_kargo_projects_error_mapper,
            request_options=request_options,
        )


class AsyncExtensionServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def extension_service_get_extension_settings(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityExtensionV1GetExtensionSettingsResponse, ExtensionServiceGetExtensionSettingsErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ext-api/v1/kargo/extensions/settings"),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityExtensionV1GetExtensionSettingsResponse],
            error_mapper=extension_service_get_extension_settings_error_mapper,
            request_options=request_options,
        )

    async def extension_service_get_kargo_analysis_logs(
        self,
        project_name: str,
        analysis_run: str,
        shard: str,
        job_namespace: str,
        job_name: str,
        container_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ExtensionServiceGetKargoAnalysisLogsErrorBody]:
        """Send a ``GET`` request.

        Args:
            project_name: Value sent with the request.
            analysis_run: Value sent with the request.
            shard: Value sent with the request.
            job_namespace: Value sent with the request.
            job_name: Value sent with the request.
            container_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ext-api/v1/kargo/extensions/logs/{project_name}/{analysis_run}/{shard}/{job_namespace}/{job_name}/{container_name}",
            ),
            path_params=[
                param[str]("project_name", project_name),
                param[str]("analysis_run", analysis_run),
                param[str]("shard", shard),
                param[str]("job_namespace", job_namespace),
                param[str]("job_name", job_name),
                param[str]("container_name", container_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[str],
            error_mapper=extension_service_get_kargo_analysis_logs_error_mapper,
            request_options=request_options,
        )

    async def extension_service_get_sync_operations_events_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse,
        ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/argocd/extensions/sync-operations-events"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest
                    | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse],
            error_mapper=extension_service_get_sync_operations_events_for_application_error_mapper,
            request_options=request_options,
        )

    async def extension_service_get_sync_operations_stats_for_application(
        self,
        body: (
            AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest
            | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse,
        ExtensionServiceGetSyncOperationsStatsForApplicationErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/argocd/extensions/sync-operations-stats"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest
                    | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse],
            error_mapper=extension_service_get_sync_operations_stats_for_application_error_mapper,
            request_options=request_options,
        )

    async def extension_service_list_audit_record_for_application(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForApplicationRequest
            | AkuityExtensionV1ListAuditRecordForApplicationRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1ListAuditRecordForApplicationResponse, ExtensionServiceListAuditRecordForApplicationErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/argocd/extensions/audit-records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1ListAuditRecordForApplicationRequest
                    | AkuityExtensionV1ListAuditRecordForApplicationRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityExtensionV1ListAuditRecordForApplicationResponse],
            error_mapper=extension_service_list_audit_record_for_application_error_mapper,
            request_options=request_options,
        )

    async def extension_service_list_audit_record_for_kargo_projects(
        self,
        body: (
            AkuityExtensionV1ListAuditRecordForKargoProjectsRequest
            | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityExtensionV1ListAuditRecordForKargoProjectsResponse,
        ExtensionServiceListAuditRecordForKargoProjectsErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ext-api/v1/kargo/extensions/audit-records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityExtensionV1ListAuditRecordForKargoProjectsRequest
                    | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityExtensionV1ListAuditRecordForKargoProjectsResponse],
            error_mapper=extension_service_list_audit_record_for_kargo_projects_error_mapper,
            request_options=request_options,
        )
