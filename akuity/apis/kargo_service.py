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
from ..errors.kargo_service_apply_kargo_instance_error import (
    KargoServiceApplyKargoInstanceErrorBody,
    kargo_service_apply_kargo_instance_error_mapper,
)
from ..errors.kargo_service_create_kargo_instance1_error import (
    KargoServiceCreateKargoInstance1ErrorBody,
    kargo_service_create_kargo_instance1_error_mapper,
)
from ..errors.kargo_service_create_kargo_instance_agent1_error import (
    KargoServiceCreateKargoInstanceAgent1ErrorBody,
    kargo_service_create_kargo_instance_agent1_error_mapper,
)
from ..errors.kargo_service_create_kargo_instance_agent_error import (
    KargoServiceCreateKargoInstanceAgentErrorBody,
    kargo_service_create_kargo_instance_agent_error_mapper,
)
from ..errors.kargo_service_create_kargo_instance_error import (
    KargoServiceCreateKargoInstanceErrorBody,
    kargo_service_create_kargo_instance_error_mapper,
)
from ..errors.kargo_service_delete_instance1_error import (
    KargoServiceDeleteInstance1ErrorBody,
    kargo_service_delete_instance1_error_mapper,
)
from ..errors.kargo_service_delete_instance_agent1_error import (
    KargoServiceDeleteInstanceAgent1ErrorBody,
    kargo_service_delete_instance_agent1_error_mapper,
)
from ..errors.kargo_service_delete_instance_agent_error import (
    KargoServiceDeleteInstanceAgentErrorBody,
    kargo_service_delete_instance_agent_error_mapper,
)
from ..errors.kargo_service_delete_instance_error import (
    KargoServiceDeleteInstanceErrorBody,
    kargo_service_delete_instance_error_mapper,
)
from ..errors.kargo_service_export_kargo_instance_error import (
    KargoServiceExportKargoInstanceErrorBody,
    kargo_service_export_kargo_instance_error_mapper,
)
from ..errors.kargo_service_get_instance_agent_command1_error import (
    KargoServiceGetInstanceAgentCommand1ErrorBody,
    kargo_service_get_instance_agent_command1_error_mapper,
)
from ..errors.kargo_service_get_instance_agent_command_error import (
    KargoServiceGetInstanceAgentCommandErrorBody,
    kargo_service_get_instance_agent_command_error_mapper,
)
from ..errors.kargo_service_get_kargo_instance1_error import (
    KargoServiceGetKargoInstance1ErrorBody,
    kargo_service_get_kargo_instance1_error_mapper,
)
from ..errors.kargo_service_get_kargo_instance_agent1_error import (
    KargoServiceGetKargoInstanceAgent1ErrorBody,
    kargo_service_get_kargo_instance_agent1_error_mapper,
)
from ..errors.kargo_service_get_kargo_instance_agent_error import (
    KargoServiceGetKargoInstanceAgentErrorBody,
    kargo_service_get_kargo_instance_agent_error_mapper,
)
from ..errors.kargo_service_get_kargo_instance_agent_manifests1_error import (
    KargoServiceGetKargoInstanceAgentManifests1ErrorBody,
    kargo_service_get_kargo_instance_agent_manifests1_error_mapper,
)
from ..errors.kargo_service_get_kargo_instance_agent_manifests_error import (
    KargoServiceGetKargoInstanceAgentManifestsErrorBody,
    kargo_service_get_kargo_instance_agent_manifests_error_mapper,
)
from ..errors.kargo_service_get_kargo_instance_error import (
    KargoServiceGetKargoInstanceErrorBody,
    kargo_service_get_kargo_instance_error_mapper,
)
from ..errors.kargo_service_get_promotion_events1_error import (
    KargoServiceGetPromotionEvents1ErrorBody,
    kargo_service_get_promotion_events1_error_mapper,
)
from ..errors.kargo_service_get_promotion_events2_error import (
    KargoServiceGetPromotionEvents2ErrorBody,
    kargo_service_get_promotion_events2_error_mapper,
)
from ..errors.kargo_service_get_promotion_events_error import (
    KargoServiceGetPromotionEventsErrorBody,
    kargo_service_get_promotion_events_error_mapper,
)
from ..errors.kargo_service_get_promotion_stats1_error import (
    KargoServiceGetPromotionStats1ErrorBody,
    kargo_service_get_promotion_stats1_error_mapper,
)
from ..errors.kargo_service_get_promotion_stats2_error import (
    KargoServiceGetPromotionStats2ErrorBody,
    kargo_service_get_promotion_stats2_error_mapper,
)
from ..errors.kargo_service_get_promotion_stats_error import (
    KargoServiceGetPromotionStatsErrorBody,
    kargo_service_get_promotion_stats_error_mapper,
)
from ..errors.kargo_service_get_stage_specific_stats1_error import (
    KargoServiceGetStageSpecificStats1ErrorBody,
    kargo_service_get_stage_specific_stats1_error_mapper,
)
from ..errors.kargo_service_get_stage_specific_stats2_error import (
    KargoServiceGetStageSpecificStats2ErrorBody,
    kargo_service_get_stage_specific_stats2_error_mapper,
)
from ..errors.kargo_service_get_stage_specific_stats_error import (
    KargoServiceGetStageSpecificStatsErrorBody,
    kargo_service_get_stage_specific_stats_error_mapper,
)
from ..errors.kargo_service_list_kargo_instance_agents1_error import (
    KargoServiceListKargoInstanceAgents1ErrorBody,
    kargo_service_list_kargo_instance_agents1_error_mapper,
)
from ..errors.kargo_service_list_kargo_instance_agents_error import (
    KargoServiceListKargoInstanceAgentsErrorBody,
    kargo_service_list_kargo_instance_agents_error_mapper,
)
from ..errors.kargo_service_list_kargo_instances1_error import (
    KargoServiceListKargoInstances1ErrorBody,
    kargo_service_list_kargo_instances1_error_mapper,
)
from ..errors.kargo_service_list_kargo_instances_error import (
    KargoServiceListKargoInstancesErrorBody,
    kargo_service_list_kargo_instances_error_mapper,
)
from ..errors.kargo_service_patch_kargo_instance1_error import (
    KargoServicePatchKargoInstance1ErrorBody,
    kargo_service_patch_kargo_instance1_error_mapper,
)
from ..errors.kargo_service_patch_kargo_instance_error import (
    KargoServicePatchKargoInstanceErrorBody,
    kargo_service_patch_kargo_instance_error_mapper,
)
from ..errors.kargo_service_regenerate_manifests1_error import (
    KargoServiceRegenerateManifests1ErrorBody,
    kargo_service_regenerate_manifests1_error_mapper,
)
from ..errors.kargo_service_regenerate_manifests_error import (
    KargoServiceRegenerateManifestsErrorBody,
    kargo_service_regenerate_manifests_error_mapper,
)
from ..errors.kargo_service_rotate_instance_agent_credentials1_error import (
    KargoServiceRotateInstanceAgentCredentials1ErrorBody,
    kargo_service_rotate_instance_agent_credentials1_error_mapper,
)
from ..errors.kargo_service_rotate_instance_agent_credentials_error import (
    KargoServiceRotateInstanceAgentCredentialsErrorBody,
    kargo_service_rotate_instance_agent_credentials_error_mapper,
)
from ..errors.kargo_service_set_agent_maintenance_mode1_error import (
    KargoServiceSetAgentMaintenanceMode1ErrorBody,
    kargo_service_set_agent_maintenance_mode1_error_mapper,
)
from ..errors.kargo_service_set_agent_maintenance_mode_error import (
    KargoServiceSetAgentMaintenanceModeErrorBody,
    kargo_service_set_agent_maintenance_mode_error_mapper,
)
from ..errors.kargo_service_update_instance_agent_version1_error import (
    KargoServiceUpdateInstanceAgentVersion1ErrorBody,
    kargo_service_update_instance_agent_version1_error_mapper,
)
from ..errors.kargo_service_update_instance_agent_version_error import (
    KargoServiceUpdateInstanceAgentVersionErrorBody,
    kargo_service_update_instance_agent_version_error_mapper,
)
from ..errors.kargo_service_update_kargo_instance_agent1_error import (
    KargoServiceUpdateKargoInstanceAgent1ErrorBody,
    kargo_service_update_kargo_instance_agent1_error_mapper,
)
from ..errors.kargo_service_update_kargo_instance_agent_error import (
    KargoServiceUpdateKargoInstanceAgentErrorBody,
    kargo_service_update_kargo_instance_agent_error_mapper,
)
from ..errors.kargo_service_update_kargo_instance_agents1_error import (
    KargoServiceUpdateKargoInstanceAgents1ErrorBody,
    kargo_service_update_kargo_instance_agents1_error_mapper,
)
from ..errors.kargo_service_update_kargo_instance_agents_error import (
    KargoServiceUpdateKargoInstanceAgentsErrorBody,
    kargo_service_update_kargo_instance_agents_error_mapper,
)
from ..errors.kargo_service_update_kargo_instance_workspace1_error import (
    KargoServiceUpdateKargoInstanceWorkspace1ErrorBody,
    kargo_service_update_kargo_instance_workspace1_error_mapper,
)
from ..errors.kargo_service_update_kargo_instance_workspace_error import (
    KargoServiceUpdateKargoInstanceWorkspaceErrorBody,
    kargo_service_update_kargo_instance_workspace_error_mapper,
)
from ..errors.kargo_service_watch_kargo_instance_agents1_error import (
    KargoServiceWatchKargoInstanceAgents1ErrorBody,
    kargo_service_watch_kargo_instance_agents1_error_mapper,
)
from ..errors.kargo_service_watch_kargo_instance_agents_error import (
    KargoServiceWatchKargoInstanceAgentsErrorBody,
    kargo_service_watch_kargo_instance_agents_error_mapper,
)
from ..errors.kargo_service_watch_kargo_instances1_error import (
    KargoServiceWatchKargoInstances1ErrorBody,
    kargo_service_watch_kargo_instances1_error_mapper,
)
from ..errors.kargo_service_watch_kargo_instances_error import (
    KargoServiceWatchKargoInstancesErrorBody,
    kargo_service_watch_kargo_instances_error_mapper,
)
from ..models.akuity_kargo_v1_apply_kargo_instance_request import (
    AkuityKargoV1ApplyKargoInstanceRequest,
    AkuityKargoV1ApplyKargoInstanceRequestDict,
)
from ..models.akuity_kargo_v1_create_kargo_instance_agent_request import (
    AkuityKargoV1CreateKargoInstanceAgentRequest,
    AkuityKargoV1CreateKargoInstanceAgentRequestDict,
)
from ..models.akuity_kargo_v1_create_kargo_instance_agent_response import AkuityKargoV1CreateKargoInstanceAgentResponse
from ..models.akuity_kargo_v1_create_kargo_instance_request import (
    AkuityKargoV1CreateKargoInstanceRequest,
    AkuityKargoV1CreateKargoInstanceRequestDict,
)
from ..models.akuity_kargo_v1_create_kargo_instance_response import AkuityKargoV1CreateKargoInstanceResponse
from ..models.akuity_kargo_v1_export_kargo_instance_response import AkuityKargoV1ExportKargoInstanceResponse
from ..models.akuity_kargo_v1_get_instance_agent_command_response import AkuityKargoV1GetInstanceAgentCommandResponse
from ..models.akuity_kargo_v1_get_kargo_instance_agent_response import AkuityKargoV1GetKargoInstanceAgentResponse
from ..models.akuity_kargo_v1_get_kargo_instance_response import AkuityKargoV1GetKargoInstanceResponse
from ..models.akuity_kargo_v1_get_promotion_events_request import (
    AkuityKargoV1GetPromotionEventsRequest,
    AkuityKargoV1GetPromotionEventsRequestDict,
)
from ..models.akuity_kargo_v1_get_promotion_events_response import AkuityKargoV1GetPromotionEventsResponse
from ..models.akuity_kargo_v1_get_promotion_stats_request import (
    AkuityKargoV1GetPromotionStatsRequest,
    AkuityKargoV1GetPromotionStatsRequestDict,
)
from ..models.akuity_kargo_v1_get_promotion_stats_response import AkuityKargoV1GetPromotionStatsResponse
from ..models.akuity_kargo_v1_get_stage_specific_stats_request import (
    AkuityKargoV1GetStageSpecificStatsRequest,
    AkuityKargoV1GetStageSpecificStatsRequestDict,
)
from ..models.akuity_kargo_v1_get_stage_specific_stats_response import AkuityKargoV1GetStageSpecificStatsResponse
from ..models.akuity_kargo_v1_list_kargo_instance_agents_response import AkuityKargoV1ListKargoInstanceAgentsResponse
from ..models.akuity_kargo_v1_list_kargo_instances_response import AkuityKargoV1ListKargoInstancesResponse
from ..models.akuity_kargo_v1_patch_kargo_instance_response import AkuityKargoV1PatchKargoInstanceResponse
from ..models.akuity_kargo_v1_regenerate_manifests_request import (
    AkuityKargoV1RegenerateManifestsRequest,
    AkuityKargoV1RegenerateManifestsRequestDict,
)
from ..models.akuity_kargo_v1_regenerate_manifests_response import AkuityKargoV1RegenerateManifestsResponse
from ..models.akuity_kargo_v1_rotate_instance_agent_credentials_request import (
    AkuityKargoV1RotateInstanceAgentCredentialsRequest,
    AkuityKargoV1RotateInstanceAgentCredentialsRequestDict,
)
from ..models.akuity_kargo_v1_rotate_instance_agent_credentials_response import (
    AkuityKargoV1RotateInstanceAgentCredentialsResponse,
)
from ..models.akuity_kargo_v1_set_agent_maintenance_mode_request import (
    AkuityKargoV1SetAgentMaintenanceModeRequest,
    AkuityKargoV1SetAgentMaintenanceModeRequestDict,
)
from ..models.akuity_kargo_v1_update_instance_agent_version_request import (
    AkuityKargoV1UpdateInstanceAgentVersionRequest,
    AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
)
from ..models.akuity_kargo_v1_update_kargo_instance_agent_request import (
    AkuityKargoV1UpdateKargoInstanceAgentRequest,
    AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
)
from ..models.akuity_kargo_v1_update_kargo_instance_agent_response import AkuityKargoV1UpdateKargoInstanceAgentResponse
from ..models.akuity_kargo_v1_update_kargo_instance_agents_request import (
    AkuityKargoV1UpdateKargoInstanceAgentsRequest,
    AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
)
from ..models.akuity_kargo_v1_update_kargo_instance_workspace_request import (
    AkuityKargoV1UpdateKargoInstanceWorkspaceRequest,
    AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
)
from ..models.akuity_kargo_v1_update_kargo_instance_workspace_response import (
    AkuityKargoV1UpdateKargoInstanceWorkspaceResponse,
)
from ..models.akuity_kargo_v1_watch_kargo_instance_agents_response import AkuityKargoV1WatchKargoInstanceAgentsResponse
from ..models.akuity_kargo_v1_watch_kargo_instances_response import AkuityKargoV1WatchKargoInstancesResponse
from ..server.server import Server


class KargoService:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KargoServiceWithRawResponse(client, server, auth)

    def kargo_service_apply_kargo_instance(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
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
            self._with_raw_response.kargo_service_apply_kargo_instance(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_create_kargo_instance(
        self,
        organization_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_create_kargo_instance(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_create_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceAgentResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_create_kargo_instance_agent(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_create_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceAgentResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_create_kargo_instance_agent_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_create_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_create_kargo_instance_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    def kargo_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_delete_instance(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_delete_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_delete_instance_agent(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_delete_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_delete_instance_agent_1(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    def kargo_service_delete_instance_1(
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
            self._with_raw_response.kargo_service_delete_instance_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def kargo_service_export_kargo_instance(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityKargoV1ExportKargoInstanceResponse:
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
            self._with_raw_response.kargo_service_export_kargo_instance(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    def kargo_service_get_instance_agent_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetInstanceAgentCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_instance_agent_command(
                organization_id,
                instance_id,
                id_,
                location_origin=location_origin,
                type_=type_,
                skip_namespace=skip_namespace,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def kargo_service_get_instance_agent_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetInstanceAgentCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_instance_agent_command_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                location_origin=location_origin,
                type_=type_,
                skip_namespace=skip_namespace,
                request_options=request_options,
            ),
        )

    def kargo_service_get_kargo_instance(
        self,
        organization_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_kargo_instance(
                organization_id, name, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_get_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceAgentResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_kargo_instance_agent(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_get_kargo_instance_agent_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_kargo_instance_agent_manifests(
                organization_id,
                instance_id,
                id_,
                skip_namespace=skip_namespace,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def kargo_service_get_kargo_instance_agent_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_kargo_instance_agent_manifests_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                skip_namespace=skip_namespace,
                request_options=request_options,
            ),
        )

    def kargo_service_get_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceAgentResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_kargo_instance_agent_1(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    def kargo_service_get_kargo_instance_1(
        self, organization_id: str, workspace_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityKargoV1GetKargoInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_kargo_instance_1(
                organization_id, workspace_id, name, request_options=request_options
            ),
        )

    def kargo_service_get_promotion_events(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_promotion_events(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_promotion_events_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_promotion_events_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_promotion_events_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_promotion_events_2(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_promotion_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_promotion_stats(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_promotion_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_promotion_stats_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_promotion_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_promotion_stats_2(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_stage_specific_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetStageSpecificStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_stage_specific_stats(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_stage_specific_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetStageSpecificStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_stage_specific_stats_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    def kargo_service_get_stage_specific_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetStageSpecificStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_get_stage_specific_stats_2(
                organization_id, body, request_options=request_options
            ),
        )

    def kargo_service_list_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ListKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_list_kargo_instance_agents(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_list_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ListKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_list_kargo_instance_agents_1(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    def kargo_service_list_kargo_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ListKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_list_kargo_instances(
                organization_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_list_kargo_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AkuityKargoV1ListKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_list_kargo_instances_1(
                organization_id, workspace_id, request_options=request_options
            ),
        )

    def kargo_service_patch_kargo_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1PatchKargoInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_patch_kargo_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_patch_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1PatchKargoInstanceResponse:
        """Send a ``PATCH`` request.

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
            self._with_raw_response.kargo_service_patch_kargo_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_regenerate_manifests(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_regenerate_manifests_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_rotate_instance_agent_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RotateInstanceAgentCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_rotate_instance_agent_credentials(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_rotate_instance_agent_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RotateInstanceAgentCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_rotate_instance_agent_credentials_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_set_agent_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_set_agent_maintenance_mode(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_set_agent_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_set_agent_maintenance_mode_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_update_instance_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_instance_agent_version(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_update_instance_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_instance_agent_version_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_update_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceAgentResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_kargo_instance_agent(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_update_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceAgentResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_kargo_instance_agent_1(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_update_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_kargo_instance_agents(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_update_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_kargo_instance_agents_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    def kargo_service_update_kargo_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceWorkspaceResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_update_kargo_instance_workspace(
                organization_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_update_kargo_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceWorkspaceResponse:
        """Send a ``PUT`` request.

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
            self._with_raw_response.kargo_service_update_kargo_instance_workspace_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    def kargo_service_watch_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_watch_kargo_instance_agents(
                organization_id,
                instance_id,
                agent_id=agent_id,
                min_agent_name=min_agent_name,
                max_agent_name=max_agent_name,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    def kargo_service_watch_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_watch_kargo_instance_agents_1(
                organization_id,
                workspace_id,
                instance_id,
                agent_id=agent_id,
                min_agent_name=min_agent_name,
                max_agent_name=max_agent_name,
                request_options=request_options,
            ),
        )

    def kargo_service_watch_kargo_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_watch_kargo_instances(
                organization_id, instance_id=instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    def kargo_service_watch_kargo_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            self._with_raw_response.kargo_service_watch_kargo_instances_1(
                organization_id, workspace_id, instance_id=instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> KargoServiceWithRawResponse:
        return self._with_raw_response


class AsyncKargoService:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKargoServiceWithRawResponse(client, server, auth)

    async def kargo_service_apply_kargo_instance(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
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
            await self._with_raw_response.kargo_service_apply_kargo_instance(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_create_kargo_instance(
        self,
        organization_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_create_kargo_instance(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_create_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceAgentResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_create_kargo_instance_agent(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_create_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceAgentResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_create_kargo_instance_agent_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_create_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1CreateKargoInstanceResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_create_kargo_instance_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    async def kargo_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_delete_instance(
                organization_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_delete_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_delete_instance_agent(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_delete_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_delete_instance_agent_1(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    async def kargo_service_delete_instance_1(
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
            await self._with_raw_response.kargo_service_delete_instance_1(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def kargo_service_export_kargo_instance(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ExportKargoInstanceResponse:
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
            await self._with_raw_response.kargo_service_export_kargo_instance(
                organization_id, workspace_id, id_, request_options=request_options
            ),
        )

    async def kargo_service_get_instance_agent_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetInstanceAgentCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_instance_agent_command(
                organization_id,
                instance_id,
                id_,
                location_origin=location_origin,
                type_=type_,
                skip_namespace=skip_namespace,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def kargo_service_get_instance_agent_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetInstanceAgentCommandResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_instance_agent_command_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                location_origin=location_origin,
                type_=type_,
                skip_namespace=skip_namespace,
                request_options=request_options,
            ),
        )

    async def kargo_service_get_kargo_instance(
        self,
        organization_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_kargo_instance(
                organization_id, name, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_get_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceAgentResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_kargo_instance_agent(
                organization_id, instance_id, id_, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_get_kargo_instance_agent_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_kargo_instance_agent_manifests(
                organization_id,
                instance_id,
                id_,
                skip_namespace=skip_namespace,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def kargo_service_get_kargo_instance_agent_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_kargo_instance_agent_manifests_1(
                organization_id,
                workspace_id,
                instance_id,
                id_,
                skip_namespace=skip_namespace,
                request_options=request_options,
            ),
        )

    async def kargo_service_get_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceAgentResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_kargo_instance_agent_1(
                organization_id, workspace_id, instance_id, id_, request_options=request_options
            ),
        )

    async def kargo_service_get_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetKargoInstanceResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_kargo_instance_1(
                organization_id, workspace_id, name, request_options=request_options
            ),
        )

    async def kargo_service_get_promotion_events(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_promotion_events(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_promotion_events_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_promotion_events_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_promotion_events_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionEventsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_promotion_events_2(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_promotion_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_promotion_stats(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_promotion_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_promotion_stats_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_promotion_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetPromotionStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_promotion_stats_2(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_stage_specific_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetStageSpecificStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_stage_specific_stats(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_stage_specific_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetStageSpecificStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_stage_specific_stats_1(
                organization_id, workspace_id, body, request_options=request_options
            ),
        )

    async def kargo_service_get_stage_specific_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1GetStageSpecificStatsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_get_stage_specific_stats_2(
                organization_id, body, request_options=request_options
            ),
        )

    async def kargo_service_list_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ListKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_list_kargo_instance_agents(
                organization_id, instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_list_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ListKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_list_kargo_instance_agents_1(
                organization_id, workspace_id, instance_id, request_options=request_options
            ),
        )

    async def kargo_service_list_kargo_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1ListKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_list_kargo_instances(
                organization_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_list_kargo_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AkuityKargoV1ListKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_list_kargo_instances_1(
                organization_id, workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_patch_kargo_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1PatchKargoInstanceResponse:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_patch_kargo_instance(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_patch_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1PatchKargoInstanceResponse:
        """Send a ``PATCH`` request.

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
            await self._with_raw_response.kargo_service_patch_kargo_instance_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_regenerate_manifests(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RegenerateManifestsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_regenerate_manifests_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_rotate_instance_agent_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RotateInstanceAgentCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_rotate_instance_agent_credentials(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_rotate_instance_agent_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1RotateInstanceAgentCredentialsResponse:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_rotate_instance_agent_credentials_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_set_agent_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_set_agent_maintenance_mode(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_set_agent_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_set_agent_maintenance_mode_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_update_instance_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_instance_agent_version(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_update_instance_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_instance_agent_version_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_update_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceAgentResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_kargo_instance_agent(
                organization_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_update_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceAgentResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_kargo_instance_agent_1(
                organization_id, workspace_id, instance_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_update_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_kargo_instance_agents(
                organization_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_update_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_kargo_instance_agents_1(
                organization_id, workspace_id, instance_id, body, request_options=request_options
            ),
        )

    async def kargo_service_update_kargo_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceWorkspaceResponse:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_update_kargo_instance_workspace(
                organization_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_update_kargo_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1UpdateKargoInstanceWorkspaceResponse:
        """Send a ``PUT`` request.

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
            await self._with_raw_response.kargo_service_update_kargo_instance_workspace_1(
                organization_id, workspace_id, id_, body, request_options=request_options
            ),
        )

    async def kargo_service_watch_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_watch_kargo_instance_agents(
                organization_id,
                instance_id,
                agent_id=agent_id,
                min_agent_name=min_agent_name,
                max_agent_name=max_agent_name,
                workspace_id=workspace_id,
                request_options=request_options,
            ),
        )

    async def kargo_service_watch_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstanceAgentsResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_watch_kargo_instance_agents_1(
                organization_id,
                workspace_id,
                instance_id,
                agent_id=agent_id,
                min_agent_name=min_agent_name,
                max_agent_name=max_agent_name,
                request_options=request_options,
            ),
        )

    async def kargo_service_watch_kargo_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_watch_kargo_instances(
                organization_id, instance_id=instance_id, workspace_id=workspace_id, request_options=request_options
            ),
        )

    async def kargo_service_watch_kargo_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AkuityKargoV1WatchKargoInstancesResponse:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK (server-streaming; grpc-gateway emits a newline-delimited JSON stream of result/error envelopes)

        Raises:
            ApiError: unauthenticated permission denied not found ``error`` is ``GoogleRpcStatus | RawError``."""
        return unwrap(
            await self._with_raw_response.kargo_service_watch_kargo_instances_1(
                organization_id, workspace_id, instance_id=instance_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncKargoServiceWithRawResponse:
        return self._with_raw_response


class KargoServiceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def kargo_service_apply_kargo_instance(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceApplyKargoInstanceErrorBody]:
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
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/apply"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_apply_kargo_instance_error_mapper,
            request_options=request_options,
        )

    def kargo_service_create_kargo_instance(
        self,
        organization_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceResponse, KargoServiceCreateKargoInstanceErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1CreateKargoInstanceResponse],
            error_mapper=kargo_service_create_kargo_instance_error_mapper,
            request_options=request_options,
        )

    def kargo_service_create_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceAgentResponse, KargoServiceCreateKargoInstanceAgentErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1CreateKargoInstanceAgentResponse],
            error_mapper=kargo_service_create_kargo_instance_agent_error_mapper,
            request_options=request_options,
        )

    def kargo_service_create_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceAgentResponse, KargoServiceCreateKargoInstanceAgent1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1CreateKargoInstanceAgentResponse],
            error_mapper=kargo_service_create_kargo_instance_agent1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_create_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceResponse, KargoServiceCreateKargoInstance1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1CreateKargoInstanceResponse],
            error_mapper=kargo_service_create_kargo_instance1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstanceErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance_error_mapper,
            request_options=request_options,
        )

    def kargo_service_delete_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstanceAgentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance_agent_error_mapper,
            request_options=request_options,
        )

    def kargo_service_delete_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstanceAgent1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance_agent1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_delete_instance_1(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstance1ErrorBody]:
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
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_export_kargo_instance(
        self, organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityKargoV1ExportKargoInstanceResponse, KargoServiceExportKargoInstanceErrorBody]:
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
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/export"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1ExportKargoInstanceResponse],
            error_mapper=kargo_service_export_kargo_instance_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_instance_agent_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetInstanceAgentCommandResponse, KargoServiceGetInstanceAgentCommandErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}/command"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetInstanceAgentCommandResponse],
            error_mapper=kargo_service_get_instance_agent_command_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_instance_agent_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetInstanceAgentCommandResponse, KargoServiceGetInstanceAgentCommand1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}/command",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetInstanceAgentCommandResponse],
            error_mapper=kargo_service_get_instance_agent_command1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_kargo_instance(
        self,
        organization_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceResponse, KargoServiceGetKargoInstanceErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{name}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("name", name)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetKargoInstanceResponse],
            error_mapper=kargo_service_get_kargo_instance_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceAgentResponse, KargoServiceGetKargoInstanceAgentErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetKargoInstanceAgentResponse],
            error_mapper=kargo_service_get_kargo_instance_agent_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_kargo_instance_agent_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, KargoServiceGetKargoInstanceAgentManifestsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}/manifests"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[bool | None]("skipNamespace", skip_namespace),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[str],
            error_mapper=kargo_service_get_kargo_instance_agent_manifests_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_kargo_instance_agent_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, KargoServiceGetKargoInstanceAgentManifests1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}/manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[bool | None]("skipNamespace", skip_namespace)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[str],
            error_mapper=kargo_service_get_kargo_instance_agent_manifests1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceAgentResponse, KargoServiceGetKargoInstanceAgent1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetKargoInstanceAgentResponse],
            error_mapper=kargo_service_get_kargo_instance_agent1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_kargo_instance_1(
        self, organization_id: str, workspace_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceResponse, KargoServiceGetKargoInstance1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{name}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("name", name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetKargoInstanceResponse],
            error_mapper=kargo_service_get_kargo_instance1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_promotion_events(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEventsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/promotions-events"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetPromotionEventsResponse],
            error_mapper=kargo_service_get_promotion_events_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_promotion_events_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEvents1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/promotions-events"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetPromotionEventsResponse],
            error_mapper=kargo_service_get_promotion_events1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_promotion_events_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEvents2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/promotions-events"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetPromotionEventsResponse],
            error_mapper=kargo_service_get_promotion_events2_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_promotion_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/promotions-stats"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetPromotionStatsResponse],
            error_mapper=kargo_service_get_promotion_stats_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_promotion_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStats1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/promotions-stats"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetPromotionStatsResponse],
            error_mapper=kargo_service_get_promotion_stats1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_promotion_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStats2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/promotions-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetPromotionStatsResponse],
            error_mapper=kargo_service_get_promotion_stats2_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_stage_specific_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/stage-specific-stats"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetStageSpecificStatsResponse],
            error_mapper=kargo_service_get_stage_specific_stats_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_stage_specific_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStats1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/stage-specific-stats"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetStageSpecificStatsResponse],
            error_mapper=kargo_service_get_stage_specific_stats1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_get_stage_specific_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStats2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/stage-specific-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1GetStageSpecificStatsResponse],
            error_mapper=kargo_service_get_stage_specific_stats2_error_mapper,
            request_options=request_options,
        )

    def kargo_service_list_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ListKargoInstanceAgentsResponse, KargoServiceListKargoInstanceAgentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1ListKargoInstanceAgentsResponse],
            error_mapper=kargo_service_list_kargo_instance_agents_error_mapper,
            request_options=request_options,
        )

    def kargo_service_list_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ListKargoInstanceAgentsResponse, KargoServiceListKargoInstanceAgents1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1ListKargoInstanceAgentsResponse],
            error_mapper=kargo_service_list_kargo_instance_agents1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_list_kargo_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ListKargoInstancesResponse, KargoServiceListKargoInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1ListKargoInstancesResponse],
            error_mapper=kargo_service_list_kargo_instances_error_mapper,
            request_options=request_options,
        )

    def kargo_service_list_kargo_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityKargoV1ListKargoInstancesResponse, KargoServiceListKargoInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1ListKargoInstancesResponse],
            error_mapper=kargo_service_list_kargo_instances1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_patch_kargo_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1PatchKargoInstanceResponse, KargoServicePatchKargoInstanceErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1PatchKargoInstanceResponse],
            error_mapper=kargo_service_patch_kargo_instance_error_mapper,
            request_options=request_options,
        )

    def kargo_service_patch_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1PatchKargoInstanceResponse, KargoServicePatchKargoInstance1ErrorBody]:
        """Send a ``PATCH`` request.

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
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1PatchKargoInstanceResponse],
            error_mapper=kargo_service_patch_kargo_instance1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1RegenerateManifestsResponse, KargoServiceRegenerateManifestsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/regenerate-manifests"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1RegenerateManifestsResponse],
            error_mapper=kargo_service_regenerate_manifests_error_mapper,
            request_options=request_options,
        )

    def kargo_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1RegenerateManifestsResponse, KargoServiceRegenerateManifests1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/regenerate-manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1RegenerateManifestsResponse],
            error_mapper=kargo_service_regenerate_manifests1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_rotate_instance_agent_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1RotateInstanceAgentCredentialsResponse, KargoServiceRotateInstanceAgentCredentialsErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/rotate-credentials"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityKargoV1RotateInstanceAgentCredentialsRequest
                    | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1RotateInstanceAgentCredentialsResponse],
            error_mapper=kargo_service_rotate_instance_agent_credentials_error_mapper,
            request_options=request_options,
        )

    def kargo_service_rotate_instance_agent_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1RotateInstanceAgentCredentialsResponse, KargoServiceRotateInstanceAgentCredentials1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/rotate-credentials",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityKargoV1RotateInstanceAgentCredentialsRequest
                    | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1RotateInstanceAgentCredentialsResponse],
            error_mapper=kargo_service_rotate_instance_agent_credentials1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_set_agent_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceSetAgentMaintenanceModeErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/set-maintenance-mode"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_set_agent_maintenance_mode_error_mapper,
            request_options=request_options,
        )

    def kargo_service_set_agent_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceSetAgentMaintenanceMode1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/set-maintenance-mode",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_set_agent_maintenance_mode1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_instance_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateInstanceAgentVersionErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/version"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_instance_agent_version_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_instance_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateInstanceAgentVersion1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/version"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_instance_agent_version1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1UpdateKargoInstanceAgentResponse, KargoServiceUpdateKargoInstanceAgentErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1UpdateKargoInstanceAgentResponse],
            error_mapper=kargo_service_update_kargo_instance_agent_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1UpdateKargoInstanceAgentResponse, KargoServiceUpdateKargoInstanceAgent1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1UpdateKargoInstanceAgentResponse],
            error_mapper=kargo_service_update_kargo_instance_agent1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateKargoInstanceAgentsErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_kargo_instance_agents_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateKargoInstanceAgents1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_kargo_instance_agents1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_kargo_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1UpdateKargoInstanceWorkspaceResponse, KargoServiceUpdateKargoInstanceWorkspaceErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{id}/transfer"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1UpdateKargoInstanceWorkspaceResponse],
            error_mapper=kargo_service_update_kargo_instance_workspace_error_mapper,
            request_options=request_options,
        )

    def kargo_service_update_kargo_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1UpdateKargoInstanceWorkspaceResponse, KargoServiceUpdateKargoInstanceWorkspace1ErrorBody
    ]:
        """Send a ``PUT`` request.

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
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/transfer"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1UpdateKargoInstanceWorkspaceResponse],
            error_mapper=kargo_service_update_kargo_instance_workspace1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_watch_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstanceAgentsResponse, KargoServiceWatchKargoInstanceAgentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("agentId", agent_id),
                param[str | None]("minAgentName", min_agent_name),
                param[str | None]("maxAgentName", max_agent_name),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1WatchKargoInstanceAgentsResponse],
            error_mapper=kargo_service_watch_kargo_instance_agents_error_mapper,
            request_options=request_options,
        )

    def kargo_service_watch_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstanceAgentsResponse, KargoServiceWatchKargoInstanceAgents1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[
                param[str | None]("agentId", agent_id),
                param[str | None]("minAgentName", min_agent_name),
                param[str | None]("maxAgentName", max_agent_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1WatchKargoInstanceAgentsResponse],
            error_mapper=kargo_service_watch_kargo_instance_agents1_error_mapper,
            request_options=request_options,
        )

    def kargo_service_watch_kargo_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstancesResponse, KargoServiceWatchKargoInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/stream/orgs/{organization_id}/kargo/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("instanceId", instance_id), param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1WatchKargoInstancesResponse],
            error_mapper=kargo_service_watch_kargo_instances_error_mapper,
            request_options=request_options,
        )

    def kargo_service_watch_kargo_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstancesResponse, KargoServiceWatchKargoInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            query_params=[param[str | None]("instanceId", instance_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=json_decoder[AkuityKargoV1WatchKargoInstancesResponse],
            error_mapper=kargo_service_watch_kargo_instances1_error_mapper,
            request_options=request_options,
        )


class AsyncKargoServiceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def kargo_service_apply_kargo_instance(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceApplyKargoInstanceErrorBody]:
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
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/apply"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_apply_kargo_instance_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_create_kargo_instance(
        self,
        organization_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceResponse, KargoServiceCreateKargoInstanceErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1CreateKargoInstanceResponse],
            error_mapper=kargo_service_create_kargo_instance_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_create_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceAgentResponse, KargoServiceCreateKargoInstanceAgentErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1CreateKargoInstanceAgentResponse],
            error_mapper=kargo_service_create_kargo_instance_agent_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_create_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceAgentResponse, KargoServiceCreateKargoInstanceAgent1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1CreateKargoInstanceAgentResponse],
            error_mapper=kargo_service_create_kargo_instance_agent1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_create_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1CreateKargoInstanceResponse, KargoServiceCreateKargoInstance1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1CreateKargoInstanceResponse],
            error_mapper=kargo_service_create_kargo_instance1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_delete_instance(
        self,
        organization_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstanceErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_delete_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstanceAgentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance_agent_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_delete_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstanceAgent1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance_agent1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_delete_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceDeleteInstance1ErrorBody]:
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
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_delete_instance1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_export_kargo_instance(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ExportKargoInstanceResponse, KargoServiceExportKargoInstanceErrorBody]:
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
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/export"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1ExportKargoInstanceResponse],
            error_mapper=kargo_service_export_kargo_instance_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_instance_agent_command(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetInstanceAgentCommandResponse, KargoServiceGetInstanceAgentCommandErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}/command"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetInstanceAgentCommandResponse],
            error_mapper=kargo_service_get_instance_agent_command_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_instance_agent_command_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        location_origin: str | None = None,
        type_: str | None = None,
        skip_namespace: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetInstanceAgentCommandResponse, KargoServiceGetInstanceAgentCommand1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            location_origin: Value sent with the request.
            type_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}/command",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[str | None]("locationOrigin", location_origin),
                param[str | None]("type", type_),
                param[bool | None]("skipNamespace", skip_namespace),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetInstanceAgentCommandResponse],
            error_mapper=kargo_service_get_instance_agent_command1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_kargo_instance(
        self,
        organization_id: str,
        name: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceResponse, KargoServiceGetKargoInstanceErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{name}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("name", name)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetKargoInstanceResponse],
            error_mapper=kargo_service_get_kargo_instance_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceAgentResponse, KargoServiceGetKargoInstanceAgentErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetKargoInstanceAgentResponse],
            error_mapper=kargo_service_get_kargo_instance_agent_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_kargo_instance_agent_manifests(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, KargoServiceGetKargoInstanceAgentManifestsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}/manifests"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[
                param[bool | None]("skipNamespace", skip_namespace),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[str],
            error_mapper=kargo_service_get_kargo_instance_agent_manifests_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_kargo_instance_agent_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        skip_namespace: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, KargoServiceGetKargoInstanceAgentManifests1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            skip_namespace: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}/manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            query_params=[param[bool | None]("skipNamespace", skip_namespace)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[str],
            error_mapper=kargo_service_get_kargo_instance_agent_manifests1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceAgentResponse, KargoServiceGetKargoInstanceAgent1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetKargoInstanceAgentResponse],
            error_mapper=kargo_service_get_kargo_instance_agent1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetKargoInstanceResponse, KargoServiceGetKargoInstance1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{name}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("name", name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetKargoInstanceResponse],
            error_mapper=kargo_service_get_kargo_instance1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_promotion_events(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEventsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/promotions-events"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetPromotionEventsResponse],
            error_mapper=kargo_service_get_promotion_events_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_promotion_events_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEvents1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/promotions-events"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetPromotionEventsResponse],
            error_mapper=kargo_service_get_promotion_events1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_promotion_events_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEvents2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/promotions-events"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetPromotionEventsResponse],
            error_mapper=kargo_service_get_promotion_events2_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_promotion_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/promotions-stats"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetPromotionStatsResponse],
            error_mapper=kargo_service_get_promotion_stats_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_promotion_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStats1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/promotions-stats"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetPromotionStatsResponse],
            error_mapper=kargo_service_get_promotion_stats1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_promotion_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStats2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/promotions-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetPromotionStatsResponse],
            error_mapper=kargo_service_get_promotion_stats2_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_stage_specific_stats(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStatsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/stage-specific-stats"),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetStageSpecificStatsResponse],
            error_mapper=kargo_service_get_stage_specific_stats_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_stage_specific_stats_1(
        self,
        organization_id: str,
        workspace_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStats1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/stage-specific-stats"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetStageSpecificStatsResponse],
            error_mapper=kargo_service_get_stage_specific_stats1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_get_stage_specific_stats_2(
        self,
        organization_id: str,
        body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStats2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/stage-specific-stats"
            ),
            path_params=[param[str]("organization_id", organization_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict](
                body
            ),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1GetStageSpecificStatsResponse],
            error_mapper=kargo_service_get_stage_specific_stats2_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_list_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ListKargoInstanceAgentsResponse, KargoServiceListKargoInstanceAgentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1ListKargoInstanceAgentsResponse],
            error_mapper=kargo_service_list_kargo_instance_agents_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_list_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ListKargoInstanceAgentsResponse, KargoServiceListKargoInstanceAgents1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1ListKargoInstanceAgentsResponse],
            error_mapper=kargo_service_list_kargo_instance_agents1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_list_kargo_instances(
        self,
        organization_id: str,
        *,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1ListKargoInstancesResponse, KargoServiceListKargoInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1ListKargoInstancesResponse],
            error_mapper=kargo_service_list_kargo_instances_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_list_kargo_instances_1(
        self, organization_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AkuityKargoV1ListKargoInstancesResponse, KargoServiceListKargoInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1ListKargoInstancesResponse],
            error_mapper=kargo_service_list_kargo_instances1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_patch_kargo_instance(
        self,
        organization_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1PatchKargoInstanceResponse, KargoServicePatchKargoInstanceErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{id}"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1PatchKargoInstanceResponse],
            error_mapper=kargo_service_patch_kargo_instance_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_patch_kargo_instance_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: dict[str, Any],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1PatchKargoInstanceResponse, KargoServicePatchKargoInstance1ErrorBody]:
        """Send a ``PATCH`` request.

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
            http_method="PATCH",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, Any]](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1PatchKargoInstanceResponse],
            error_mapper=kargo_service_patch_kargo_instance1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_regenerate_manifests(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1RegenerateManifestsResponse, KargoServiceRegenerateManifestsErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/regenerate-manifests"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1RegenerateManifestsResponse],
            error_mapper=kargo_service_regenerate_manifests_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_regenerate_manifests_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1RegenerateManifestsResponse, KargoServiceRegenerateManifests1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/regenerate-manifests",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1RegenerateManifestsResponse],
            error_mapper=kargo_service_regenerate_manifests1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_rotate_instance_agent_credentials(
        self,
        organization_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1RotateInstanceAgentCredentialsResponse, KargoServiceRotateInstanceAgentCredentialsErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/rotate-credentials"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityKargoV1RotateInstanceAgentCredentialsRequest
                    | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1RotateInstanceAgentCredentialsResponse],
            error_mapper=kargo_service_rotate_instance_agent_credentials_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_rotate_instance_agent_credentials_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: (
            AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1RotateInstanceAgentCredentialsResponse, KargoServiceRotateInstanceAgentCredentials1ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/rotate-credentials",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AkuityKargoV1RotateInstanceAgentCredentialsRequest
                    | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict
                )
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1RotateInstanceAgentCredentialsResponse],
            error_mapper=kargo_service_rotate_instance_agent_credentials1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_set_agent_maintenance_mode(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceSetAgentMaintenanceModeErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/set-maintenance-mode"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_set_agent_maintenance_mode_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_set_agent_maintenance_mode_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceSetAgentMaintenanceMode1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/set-maintenance-mode",
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_set_agent_maintenance_mode1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_instance_agent_version(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateInstanceAgentVersionErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/version"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_instance_agent_version_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_instance_agent_version_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateInstanceAgentVersion1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/version"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_instance_agent_version1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_kargo_instance_agent(
        self,
        organization_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1UpdateKargoInstanceAgentResponse, KargoServiceUpdateKargoInstanceAgentErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1UpdateKargoInstanceAgentResponse],
            error_mapper=kargo_service_update_kargo_instance_agent_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_kargo_instance_agent_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1UpdateKargoInstanceAgentResponse, KargoServiceUpdateKargoInstanceAgent1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1UpdateKargoInstanceAgentResponse],
            error_mapper=kargo_service_update_kargo_instance_agent1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateKargoInstanceAgentsErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents"),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_kargo_instance_agents_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], KargoServiceUpdateKargoInstanceAgents1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=kargo_service_update_kargo_instance_agents1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_kargo_instance_workspace(
        self,
        organization_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1UpdateKargoInstanceWorkspaceResponse, KargoServiceUpdateKargoInstanceWorkspaceErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            organization_id: Value sent with the request.
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/v1/orgs/{organization_id}/kargo/instances/{id}/transfer"),
            path_params=[param[str]("organization_id", organization_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1UpdateKargoInstanceWorkspaceResponse],
            error_mapper=kargo_service_update_kargo_instance_workspace_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_update_kargo_instance_workspace_1(
        self,
        organization_id: str,
        workspace_id: str,
        id_: str,
        body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        AkuityKargoV1UpdateKargoInstanceWorkspaceResponse, KargoServiceUpdateKargoInstanceWorkspace1ErrorBody
    ]:
        """Send a ``PUT`` request.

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
            http_method="PUT",
            url_template=self._server.default(
                "/api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/transfer"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("id", id_),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict
            ](body),
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1UpdateKargoInstanceWorkspaceResponse],
            error_mapper=kargo_service_update_kargo_instance_workspace1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_watch_kargo_instance_agents(
        self,
        organization_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstanceAgentsResponse, KargoServiceWatchKargoInstanceAgentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("instance_id", instance_id)],
            query_params=[
                param[str | None]("agentId", agent_id),
                param[str | None]("minAgentName", min_agent_name),
                param[str | None]("maxAgentName", max_agent_name),
                param[str | None]("workspaceId", workspace_id),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1WatchKargoInstanceAgentsResponse],
            error_mapper=kargo_service_watch_kargo_instance_agents_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_watch_kargo_instance_agents_1(
        self,
        organization_id: str,
        workspace_id: str,
        instance_id: str,
        *,
        agent_id: str | None = None,
        min_agent_name: str | None = None,
        max_agent_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstanceAgentsResponse, KargoServiceWatchKargoInstanceAgents1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            agent_id: Value sent with the request.
            min_agent_name: Value sent with the request.
            max_agent_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents"
            ),
            path_params=[
                param[str]("organization_id", organization_id),
                param[str]("workspace_id", workspace_id),
                param[str]("instance_id", instance_id),
            ],
            query_params=[
                param[str | None]("agentId", agent_id),
                param[str | None]("minAgentName", min_agent_name),
                param[str | None]("maxAgentName", max_agent_name),
            ],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1WatchKargoInstanceAgentsResponse],
            error_mapper=kargo_service_watch_kargo_instance_agents1_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_watch_kargo_instances(
        self,
        organization_id: str,
        *,
        instance_id: str | None = None,
        workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstancesResponse, KargoServiceWatchKargoInstancesErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            instance_id: Value sent with the request.
            workspace_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/stream/orgs/{organization_id}/kargo/instances"),
            path_params=[param[str]("organization_id", organization_id)],
            query_params=[param[str | None]("instanceId", instance_id), param[str | None]("workspaceId", workspace_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1WatchKargoInstancesResponse],
            error_mapper=kargo_service_watch_kargo_instances_error_mapper,
            request_options=request_options,
        )

    async def kargo_service_watch_kargo_instances_1(
        self,
        organization_id: str,
        workspace_id: str,
        *,
        instance_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AkuityKargoV1WatchKargoInstancesResponse, KargoServiceWatchKargoInstances1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            organization_id: Value sent with the request.
            workspace_id: Value sent with the request.
            instance_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances"
            ),
            path_params=[param[str]("organization_id", organization_id), param[str]("workspace_id", workspace_id)],
            query_params=[param[str | None]("instanceId", instance_id)],
            auth_scheme=self._auth.basic_auth,
            decoder=async_json_decoder[AkuityKargoV1WatchKargoInstancesResponse],
            error_mapper=kargo_service_watch_kargo_instances1_error_mapper,
            request_options=request_options,
        )
