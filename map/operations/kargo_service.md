<!-- Generated file — do not edit; regenerated with the SDK. -->

# KargoService — operations

Accessor: `client.kargo_service` · Source: `akuity/apis/kargo_service.py` · 51 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.kargo_service.kargo_service_apply_kargo_instance

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/apply`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_apply_kargo_instance(organization_id: str, workspace_id: str, id_: str, body: AkuityKargoV1ApplyKargoInstanceRequest | AkuityKargoV1ApplyKargoInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceApplyKargoInstanceErrorBody]`
- **Error**: `KargoServiceApplyKargoInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1ApplyKargoInstanceRequest` | `akuity/models/akuity_kargo_v1_apply_kargo_instance_request.py` |
| `AkuityKargoV1ApplyKargoInstanceRequestDict` | `akuity/models/akuity_kargo_v1_apply_kargo_instance_request.py` |
| `KargoServiceApplyKargoInstanceErrorBody` | `akuity/errors/kargo_service_apply_kargo_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_create_kargo_instance

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_create_kargo_instance(organization_id: str, body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1CreateKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1CreateKargoInstanceResponse, KargoServiceCreateKargoInstanceErrorBody]`
- **Error**: `KargoServiceCreateKargoInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1CreateKargoInstanceRequest` | `akuity/models/akuity_kargo_v1_create_kargo_instance_request.py` |
| `AkuityKargoV1CreateKargoInstanceRequestDict` | `akuity/models/akuity_kargo_v1_create_kargo_instance_request.py` |
| `AkuityKargoV1CreateKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_create_kargo_instance_response.py` |
| `KargoServiceCreateKargoInstanceErrorBody` | `akuity/errors/kargo_service_create_kargo_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_create_kargo_instance_agent

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_create_kargo_instance_agent(organization_id: str, instance_id: str, body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1CreateKargoInstanceAgentResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1CreateKargoInstanceAgentResponse, KargoServiceCreateKargoInstanceAgentErrorBody]`
- **Error**: `KargoServiceCreateKargoInstanceAgentErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1CreateKargoInstanceAgentRequest` | `akuity/models/akuity_kargo_v1_create_kargo_instance_agent_request.py` |
| `AkuityKargoV1CreateKargoInstanceAgentRequestDict` | `akuity/models/akuity_kargo_v1_create_kargo_instance_agent_request.py` |
| `AkuityKargoV1CreateKargoInstanceAgentResponse` | `akuity/models/akuity_kargo_v1_create_kargo_instance_agent_response.py` |
| `KargoServiceCreateKargoInstanceAgentErrorBody` | `akuity/errors/kargo_service_create_kargo_instance_agent_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_create_kargo_instance_agent_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_create_kargo_instance_agent_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityKargoV1CreateKargoInstanceAgentRequest | AkuityKargoV1CreateKargoInstanceAgentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1CreateKargoInstanceAgentResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1CreateKargoInstanceAgentResponse, KargoServiceCreateKargoInstanceAgent1ErrorBody]`
- **Error**: `KargoServiceCreateKargoInstanceAgent1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1CreateKargoInstanceAgentRequest` | `akuity/models/akuity_kargo_v1_create_kargo_instance_agent_request.py` |
| `AkuityKargoV1CreateKargoInstanceAgentRequestDict` | `akuity/models/akuity_kargo_v1_create_kargo_instance_agent_request.py` |
| `AkuityKargoV1CreateKargoInstanceAgentResponse` | `akuity/models/akuity_kargo_v1_create_kargo_instance_agent_response.py` |
| `KargoServiceCreateKargoInstanceAgent1ErrorBody` | `akuity/errors/kargo_service_create_kargo_instance_agent1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_create_kargo_instance_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_create_kargo_instance_1(organization_id: str, workspace_id: str, body: AkuityKargoV1CreateKargoInstanceRequest | AkuityKargoV1CreateKargoInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1CreateKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1CreateKargoInstanceResponse, KargoServiceCreateKargoInstance1ErrorBody]`
- **Error**: `KargoServiceCreateKargoInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1CreateKargoInstanceRequest` | `akuity/models/akuity_kargo_v1_create_kargo_instance_request.py` |
| `AkuityKargoV1CreateKargoInstanceRequestDict` | `akuity/models/akuity_kargo_v1_create_kargo_instance_request.py` |
| `AkuityKargoV1CreateKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_create_kargo_instance_response.py` |
| `KargoServiceCreateKargoInstance1ErrorBody` | `akuity/errors/kargo_service_create_kargo_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_delete_instance

- **Route**: `DELETE /api/v1/orgs/{organization_id}/kargo/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_delete_instance(organization_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`
- **Params**: `organization_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceDeleteInstanceErrorBody]`
- **Error**: `KargoServiceDeleteInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KargoServiceDeleteInstanceErrorBody` | `akuity/errors/kargo_service_delete_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_delete_instance_agent

- **Route**: `DELETE /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_delete_instance_agent(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceDeleteInstanceAgentErrorBody]`
- **Error**: `KargoServiceDeleteInstanceAgentErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KargoServiceDeleteInstanceAgentErrorBody` | `akuity/errors/kargo_service_delete_instance_agent_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_delete_instance_agent_1

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_delete_instance_agent_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceDeleteInstanceAgent1ErrorBody]`
- **Error**: `KargoServiceDeleteInstanceAgent1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KargoServiceDeleteInstanceAgent1ErrorBody` | `akuity/errors/kargo_service_delete_instance_agent1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_delete_instance_1

- **Route**: `DELETE /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_delete_instance_1(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceDeleteInstance1ErrorBody]`
- **Error**: `KargoServiceDeleteInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KargoServiceDeleteInstance1ErrorBody` | `akuity/errors/kargo_service_delete_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_export_kargo_instance

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/export`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_export_kargo_instance(organization_id: str, workspace_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityKargoV1ExportKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1ExportKargoInstanceResponse, KargoServiceExportKargoInstanceErrorBody]`
- **Error**: `KargoServiceExportKargoInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1ExportKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_export_kargo_instance_response.py` |
| `KargoServiceExportKargoInstanceErrorBody` | `akuity/errors/kargo_service_export_kargo_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_instance_agent_command

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}/command`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_instance_agent_command(organization_id: str, instance_id: str, id_: str, *, location_origin: str | None = None, type_: str | None = None, skip_namespace: bool | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `location_origin` — query `locationOrigin` · `type_` — query `type` · `skip_namespace` — query `skipNamespace` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1GetInstanceAgentCommandResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetInstanceAgentCommandResponse, KargoServiceGetInstanceAgentCommandErrorBody]`
- **Error**: `KargoServiceGetInstanceAgentCommandErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetInstanceAgentCommandResponse` | `akuity/models/akuity_kargo_v1_get_instance_agent_command_response.py` |
| `KargoServiceGetInstanceAgentCommandErrorBody` | `akuity/errors/kargo_service_get_instance_agent_command_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_instance_agent_command_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}/command`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_instance_agent_command_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, location_origin: str | None = None, type_: str | None = None, skip_namespace: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `location_origin` — query `locationOrigin` · `type_` — query `type` · `skip_namespace` — query `skipNamespace`
- **Returns (parsed)**: `AkuityKargoV1GetInstanceAgentCommandResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetInstanceAgentCommandResponse, KargoServiceGetInstanceAgentCommand1ErrorBody]`
- **Error**: `KargoServiceGetInstanceAgentCommand1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetInstanceAgentCommandResponse` | `akuity/models/akuity_kargo_v1_get_instance_agent_command_response.py` |
| `KargoServiceGetInstanceAgentCommand1ErrorBody` | `akuity/errors/kargo_service_get_instance_agent_command1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_kargo_instance

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo/instances/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_kargo_instance(organization_id: str, name: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `name`
- **Params**: `organization_id` — path · `name` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1GetKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetKargoInstanceResponse, KargoServiceGetKargoInstanceErrorBody]`
- **Error**: `KargoServiceGetKargoInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_get_kargo_instance_response.py` |
| `KargoServiceGetKargoInstanceErrorBody` | `akuity/errors/kargo_service_get_kargo_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_kargo_instance_agent

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_kargo_instance_agent(organization_id: str, instance_id: str, id_: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1GetKargoInstanceAgentResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetKargoInstanceAgentResponse, KargoServiceGetKargoInstanceAgentErrorBody]`
- **Error**: `KargoServiceGetKargoInstanceAgentErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetKargoInstanceAgentResponse` | `akuity/models/akuity_kargo_v1_get_kargo_instance_agent_response.py` |
| `KargoServiceGetKargoInstanceAgentErrorBody` | `akuity/errors/kargo_service_get_kargo_instance_agent_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_kargo_instance_agent_manifests

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}/manifests`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_kargo_instance_agent_manifests(organization_id: str, instance_id: str, id_: str, *, skip_namespace: bool | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `skip_namespace` — query `skipNamespace` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, KargoServiceGetKargoInstanceAgentManifestsErrorBody]`
- **Error**: `KargoServiceGetKargoInstanceAgentManifestsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KargoServiceGetKargoInstanceAgentManifestsErrorBody` | `akuity/errors/kargo_service_get_kargo_instance_agent_manifests_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_kargo_instance_agent_manifests_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}/manifests`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_kargo_instance_agent_manifests_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, skip_namespace: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `skip_namespace` — query `skipNamespace`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, KargoServiceGetKargoInstanceAgentManifests1ErrorBody]`
- **Error**: `KargoServiceGetKargoInstanceAgentManifests1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KargoServiceGetKargoInstanceAgentManifests1ErrorBody` | `akuity/errors/kargo_service_get_kargo_instance_agent_manifests1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_kargo_instance_agent_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_kargo_instance_agent_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id`
- **Returns (parsed)**: `AkuityKargoV1GetKargoInstanceAgentResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetKargoInstanceAgentResponse, KargoServiceGetKargoInstanceAgent1ErrorBody]`
- **Error**: `KargoServiceGetKargoInstanceAgent1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetKargoInstanceAgentResponse` | `akuity/models/akuity_kargo_v1_get_kargo_instance_agent_response.py` |
| `KargoServiceGetKargoInstanceAgent1ErrorBody` | `akuity/errors/kargo_service_get_kargo_instance_agent1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_kargo_instance_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{name}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_kargo_instance_1(organization_id: str, workspace_id: str, name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `name`
- **Params**: `organization_id` — path · `workspace_id` — path · `name` — path
- **Returns (parsed)**: `AkuityKargoV1GetKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetKargoInstanceResponse, KargoServiceGetKargoInstance1ErrorBody]`
- **Error**: `KargoServiceGetKargoInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_get_kargo_instance_response.py` |
| `KargoServiceGetKargoInstance1ErrorBody` | `akuity/errors/kargo_service_get_kargo_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_promotion_events

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/promotions-events`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_promotion_events(organization_id: str, body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetPromotionEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEventsErrorBody]`
- **Error**: `KargoServiceGetPromotionEventsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetPromotionEventsRequest` | `akuity/models/akuity_kargo_v1_get_promotion_events_request.py` |
| `AkuityKargoV1GetPromotionEventsRequestDict` | `akuity/models/akuity_kargo_v1_get_promotion_events_request.py` |
| `AkuityKargoV1GetPromotionEventsResponse` | `akuity/models/akuity_kargo_v1_get_promotion_events_response.py` |
| `KargoServiceGetPromotionEventsErrorBody` | `akuity/errors/kargo_service_get_promotion_events_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_promotion_events_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/promotions-events`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_promotion_events_1(organization_id: str, workspace_id: str, body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetPromotionEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEvents1ErrorBody]`
- **Error**: `KargoServiceGetPromotionEvents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetPromotionEventsRequest` | `akuity/models/akuity_kargo_v1_get_promotion_events_request.py` |
| `AkuityKargoV1GetPromotionEventsRequestDict` | `akuity/models/akuity_kargo_v1_get_promotion_events_request.py` |
| `AkuityKargoV1GetPromotionEventsResponse` | `akuity/models/akuity_kargo_v1_get_promotion_events_response.py` |
| `KargoServiceGetPromotionEvents1ErrorBody` | `akuity/errors/kargo_service_get_promotion_events1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_promotion_events_2

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/promotions-events`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_promotion_events_2(organization_id: str, body: AkuityKargoV1GetPromotionEventsRequest | AkuityKargoV1GetPromotionEventsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetPromotionEventsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetPromotionEventsResponse, KargoServiceGetPromotionEvents2ErrorBody]`
- **Error**: `KargoServiceGetPromotionEvents2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetPromotionEventsRequest` | `akuity/models/akuity_kargo_v1_get_promotion_events_request.py` |
| `AkuityKargoV1GetPromotionEventsRequestDict` | `akuity/models/akuity_kargo_v1_get_promotion_events_request.py` |
| `AkuityKargoV1GetPromotionEventsResponse` | `akuity/models/akuity_kargo_v1_get_promotion_events_response.py` |
| `KargoServiceGetPromotionEvents2ErrorBody` | `akuity/errors/kargo_service_get_promotion_events2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_promotion_stats

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/promotions-stats`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_promotion_stats(organization_id: str, body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetPromotionStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStatsErrorBody]`
- **Error**: `KargoServiceGetPromotionStatsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetPromotionStatsRequest` | `akuity/models/akuity_kargo_v1_get_promotion_stats_request.py` |
| `AkuityKargoV1GetPromotionStatsRequestDict` | `akuity/models/akuity_kargo_v1_get_promotion_stats_request.py` |
| `AkuityKargoV1GetPromotionStatsResponse` | `akuity/models/akuity_kargo_v1_get_promotion_stats_response.py` |
| `KargoServiceGetPromotionStatsErrorBody` | `akuity/errors/kargo_service_get_promotion_stats_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_promotion_stats_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/promotions-stats`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_promotion_stats_1(organization_id: str, workspace_id: str, body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetPromotionStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStats1ErrorBody]`
- **Error**: `KargoServiceGetPromotionStats1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetPromotionStatsRequest` | `akuity/models/akuity_kargo_v1_get_promotion_stats_request.py` |
| `AkuityKargoV1GetPromotionStatsRequestDict` | `akuity/models/akuity_kargo_v1_get_promotion_stats_request.py` |
| `AkuityKargoV1GetPromotionStatsResponse` | `akuity/models/akuity_kargo_v1_get_promotion_stats_response.py` |
| `KargoServiceGetPromotionStats1ErrorBody` | `akuity/errors/kargo_service_get_promotion_stats1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_promotion_stats_2

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/promotions-stats`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_promotion_stats_2(organization_id: str, body: AkuityKargoV1GetPromotionStatsRequest | AkuityKargoV1GetPromotionStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetPromotionStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetPromotionStatsResponse, KargoServiceGetPromotionStats2ErrorBody]`
- **Error**: `KargoServiceGetPromotionStats2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetPromotionStatsRequest` | `akuity/models/akuity_kargo_v1_get_promotion_stats_request.py` |
| `AkuityKargoV1GetPromotionStatsRequestDict` | `akuity/models/akuity_kargo_v1_get_promotion_stats_request.py` |
| `AkuityKargoV1GetPromotionStatsResponse` | `akuity/models/akuity_kargo_v1_get_promotion_stats_response.py` |
| `KargoServiceGetPromotionStats2ErrorBody` | `akuity/errors/kargo_service_get_promotion_stats2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_stage_specific_stats

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/stage-specific-stats`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_stage_specific_stats(organization_id: str, body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetStageSpecificStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStatsErrorBody]`
- **Error**: `KargoServiceGetStageSpecificStatsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetStageSpecificStatsRequest` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_request.py` |
| `AkuityKargoV1GetStageSpecificStatsRequestDict` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_request.py` |
| `AkuityKargoV1GetStageSpecificStatsResponse` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_response.py` |
| `KargoServiceGetStageSpecificStatsErrorBody` | `akuity/errors/kargo_service_get_stage_specific_stats_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_stage_specific_stats_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/stage-specific-stats`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_stage_specific_stats_1(organization_id: str, workspace_id: str, body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetStageSpecificStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStats1ErrorBody]`
- **Error**: `KargoServiceGetStageSpecificStats1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetStageSpecificStatsRequest` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_request.py` |
| `AkuityKargoV1GetStageSpecificStatsRequestDict` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_request.py` |
| `AkuityKargoV1GetStageSpecificStatsResponse` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_response.py` |
| `KargoServiceGetStageSpecificStats1ErrorBody` | `akuity/errors/kargo_service_get_stage_specific_stats1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_get_stage_specific_stats_2

- **Route**: `POST /ext-api/v1/argocd/extensions/kubevision/orgs/{organization_id}/kargo/instances/stage-specific-stats`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_get_stage_specific_stats_2(organization_id: str, body: AkuityKargoV1GetStageSpecificStatsRequest | AkuityKargoV1GetStageSpecificStatsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `body`
- **Params**: `organization_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1GetStageSpecificStatsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1GetStageSpecificStatsResponse, KargoServiceGetStageSpecificStats2ErrorBody]`
- **Error**: `KargoServiceGetStageSpecificStats2ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1GetStageSpecificStatsRequest` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_request.py` |
| `AkuityKargoV1GetStageSpecificStatsRequestDict` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_request.py` |
| `AkuityKargoV1GetStageSpecificStatsResponse` | `akuity/models/akuity_kargo_v1_get_stage_specific_stats_response.py` |
| `KargoServiceGetStageSpecificStats2ErrorBody` | `akuity/errors/kargo_service_get_stage_specific_stats2_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_list_kargo_instance_agents

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_list_kargo_instance_agents(organization_id: str, instance_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1ListKargoInstanceAgentsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1ListKargoInstanceAgentsResponse, KargoServiceListKargoInstanceAgentsErrorBody]`
- **Error**: `KargoServiceListKargoInstanceAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1ListKargoInstanceAgentsResponse` | `akuity/models/akuity_kargo_v1_list_kargo_instance_agents_response.py` |
| `KargoServiceListKargoInstanceAgentsErrorBody` | `akuity/errors/kargo_service_list_kargo_instance_agents_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_list_kargo_instance_agents_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_list_kargo_instance_agents_1(organization_id: str, workspace_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path
- **Returns (parsed)**: `AkuityKargoV1ListKargoInstanceAgentsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1ListKargoInstanceAgentsResponse, KargoServiceListKargoInstanceAgents1ErrorBody]`
- **Error**: `KargoServiceListKargoInstanceAgents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1ListKargoInstanceAgentsResponse` | `akuity/models/akuity_kargo_v1_list_kargo_instance_agents_response.py` |
| `KargoServiceListKargoInstanceAgents1ErrorBody` | `akuity/errors/kargo_service_list_kargo_instance_agents1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_list_kargo_instances

- **Route**: `GET /api/v1/orgs/{organization_id}/kargo/instances`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_list_kargo_instances(organization_id: str, *, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1ListKargoInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1ListKargoInstancesResponse, KargoServiceListKargoInstancesErrorBody]`
- **Error**: `KargoServiceListKargoInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1ListKargoInstancesResponse` | `akuity/models/akuity_kargo_v1_list_kargo_instances_response.py` |
| `KargoServiceListKargoInstancesErrorBody` | `akuity/errors/kargo_service_list_kargo_instances_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_list_kargo_instances_1

- **Route**: `GET /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_list_kargo_instances_1(organization_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path
- **Returns (parsed)**: `AkuityKargoV1ListKargoInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1ListKargoInstancesResponse, KargoServiceListKargoInstances1ErrorBody]`
- **Error**: `KargoServiceListKargoInstances1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1ListKargoInstancesResponse` | `akuity/models/akuity_kargo_v1_list_kargo_instances_response.py` |
| `KargoServiceListKargoInstances1ErrorBody` | `akuity/errors/kargo_service_list_kargo_instances1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_patch_kargo_instance

- **Route**: `PATCH /api/v1/orgs/{organization_id}/kargo/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_patch_kargo_instance(organization_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1PatchKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1PatchKargoInstanceResponse, KargoServicePatchKargoInstanceErrorBody]`
- **Error**: `KargoServicePatchKargoInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1PatchKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_patch_kargo_instance_response.py` |
| `KargoServicePatchKargoInstanceErrorBody` | `akuity/errors/kargo_service_patch_kargo_instance_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_patch_kargo_instance_1

- **Route**: `PATCH /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_patch_kargo_instance_1(organization_id: str, workspace_id: str, id_: str, body: dict[str, Any], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1PatchKargoInstanceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1PatchKargoInstanceResponse, KargoServicePatchKargoInstance1ErrorBody]`
- **Error**: `KargoServicePatchKargoInstance1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1PatchKargoInstanceResponse` | `akuity/models/akuity_kargo_v1_patch_kargo_instance_response.py` |
| `KargoServicePatchKargoInstance1ErrorBody` | `akuity/errors/kargo_service_patch_kargo_instance1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_regenerate_manifests

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/regenerate-manifests`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_regenerate_manifests(organization_id: str, instance_id: str, body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1RegenerateManifestsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1RegenerateManifestsResponse, KargoServiceRegenerateManifestsErrorBody]`
- **Error**: `KargoServiceRegenerateManifestsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1RegenerateManifestsRequest` | `akuity/models/akuity_kargo_v1_regenerate_manifests_request.py` |
| `AkuityKargoV1RegenerateManifestsRequestDict` | `akuity/models/akuity_kargo_v1_regenerate_manifests_request.py` |
| `AkuityKargoV1RegenerateManifestsResponse` | `akuity/models/akuity_kargo_v1_regenerate_manifests_response.py` |
| `KargoServiceRegenerateManifestsErrorBody` | `akuity/errors/kargo_service_regenerate_manifests_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_regenerate_manifests_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/regenerate-manifests`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_regenerate_manifests_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityKargoV1RegenerateManifestsRequest | AkuityKargoV1RegenerateManifestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1RegenerateManifestsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1RegenerateManifestsResponse, KargoServiceRegenerateManifests1ErrorBody]`
- **Error**: `KargoServiceRegenerateManifests1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1RegenerateManifestsRequest` | `akuity/models/akuity_kargo_v1_regenerate_manifests_request.py` |
| `AkuityKargoV1RegenerateManifestsRequestDict` | `akuity/models/akuity_kargo_v1_regenerate_manifests_request.py` |
| `AkuityKargoV1RegenerateManifestsResponse` | `akuity/models/akuity_kargo_v1_regenerate_manifests_response.py` |
| `KargoServiceRegenerateManifests1ErrorBody` | `akuity/errors/kargo_service_regenerate_manifests1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_rotate_instance_agent_credentials

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/rotate-credentials`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_rotate_instance_agent_credentials(organization_id: str, instance_id: str, body: AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1RotateInstanceAgentCredentialsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1RotateInstanceAgentCredentialsResponse, KargoServiceRotateInstanceAgentCredentialsErrorBody]`
- **Error**: `KargoServiceRotateInstanceAgentCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1RotateInstanceAgentCredentialsRequest` | `akuity/models/akuity_kargo_v1_rotate_instance_agent_credentials_request.py` |
| `AkuityKargoV1RotateInstanceAgentCredentialsRequestDict` | `akuity/models/akuity_kargo_v1_rotate_instance_agent_credentials_request.py` |
| `AkuityKargoV1RotateInstanceAgentCredentialsResponse` | `akuity/models/akuity_kargo_v1_rotate_instance_agent_credentials_response.py` |
| `KargoServiceRotateInstanceAgentCredentialsErrorBody` | `akuity/errors/kargo_service_rotate_instance_agent_credentials_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_rotate_instance_agent_credentials_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/rotate-credentials`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_rotate_instance_agent_credentials_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityKargoV1RotateInstanceAgentCredentialsRequest | AkuityKargoV1RotateInstanceAgentCredentialsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1RotateInstanceAgentCredentialsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1RotateInstanceAgentCredentialsResponse, KargoServiceRotateInstanceAgentCredentials1ErrorBody]`
- **Error**: `KargoServiceRotateInstanceAgentCredentials1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1RotateInstanceAgentCredentialsRequest` | `akuity/models/akuity_kargo_v1_rotate_instance_agent_credentials_request.py` |
| `AkuityKargoV1RotateInstanceAgentCredentialsRequestDict` | `akuity/models/akuity_kargo_v1_rotate_instance_agent_credentials_request.py` |
| `AkuityKargoV1RotateInstanceAgentCredentialsResponse` | `akuity/models/akuity_kargo_v1_rotate_instance_agent_credentials_response.py` |
| `KargoServiceRotateInstanceAgentCredentials1ErrorBody` | `akuity/errors/kargo_service_rotate_instance_agent_credentials1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_set_agent_maintenance_mode

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/set-maintenance-mode`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_set_agent_maintenance_mode(organization_id: str, instance_id: str, body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceSetAgentMaintenanceModeErrorBody]`
- **Error**: `KargoServiceSetAgentMaintenanceModeErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1SetAgentMaintenanceModeRequest` | `akuity/models/akuity_kargo_v1_set_agent_maintenance_mode_request.py` |
| `AkuityKargoV1SetAgentMaintenanceModeRequestDict` | `akuity/models/akuity_kargo_v1_set_agent_maintenance_mode_request.py` |
| `KargoServiceSetAgentMaintenanceModeErrorBody` | `akuity/errors/kargo_service_set_agent_maintenance_mode_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_set_agent_maintenance_mode_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/set-maintenance-mode`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_set_agent_maintenance_mode_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityKargoV1SetAgentMaintenanceModeRequest | AkuityKargoV1SetAgentMaintenanceModeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceSetAgentMaintenanceMode1ErrorBody]`
- **Error**: `KargoServiceSetAgentMaintenanceMode1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1SetAgentMaintenanceModeRequest` | `akuity/models/akuity_kargo_v1_set_agent_maintenance_mode_request.py` |
| `AkuityKargoV1SetAgentMaintenanceModeRequestDict` | `akuity/models/akuity_kargo_v1_set_agent_maintenance_mode_request.py` |
| `KargoServiceSetAgentMaintenanceMode1ErrorBody` | `akuity/errors/kargo_service_set_agent_maintenance_mode1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_instance_agent_version

- **Route**: `POST /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/version`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_instance_agent_version(organization_id: str, instance_id: str, body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceUpdateInstanceAgentVersionErrorBody]`
- **Error**: `KargoServiceUpdateInstanceAgentVersionErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateInstanceAgentVersionRequest` | `akuity/models/akuity_kargo_v1_update_instance_agent_version_request.py` |
| `AkuityKargoV1UpdateInstanceAgentVersionRequestDict` | `akuity/models/akuity_kargo_v1_update_instance_agent_version_request.py` |
| `KargoServiceUpdateInstanceAgentVersionErrorBody` | `akuity/errors/kargo_service_update_instance_agent_version_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_instance_agent_version_1

- **Route**: `POST /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/version`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_instance_agent_version_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityKargoV1UpdateInstanceAgentVersionRequest | AkuityKargoV1UpdateInstanceAgentVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceUpdateInstanceAgentVersion1ErrorBody]`
- **Error**: `KargoServiceUpdateInstanceAgentVersion1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateInstanceAgentVersionRequest` | `akuity/models/akuity_kargo_v1_update_instance_agent_version_request.py` |
| `AkuityKargoV1UpdateInstanceAgentVersionRequestDict` | `akuity/models/akuity_kargo_v1_update_instance_agent_version_request.py` |
| `KargoServiceUpdateInstanceAgentVersion1ErrorBody` | `akuity/errors/kargo_service_update_instance_agent_version1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_kargo_instance_agent

- **Route**: `PUT /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_kargo_instance_agent(organization_id: str, instance_id: str, id_: str, body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1UpdateKargoInstanceAgentResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1UpdateKargoInstanceAgentResponse, KargoServiceUpdateKargoInstanceAgentErrorBody]`
- **Error**: `KargoServiceUpdateKargoInstanceAgentErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateKargoInstanceAgentRequest` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agent_request.py` |
| `AkuityKargoV1UpdateKargoInstanceAgentRequestDict` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agent_request.py` |
| `AkuityKargoV1UpdateKargoInstanceAgentResponse` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agent_response.py` |
| `KargoServiceUpdateKargoInstanceAgentErrorBody` | `akuity/errors/kargo_service_update_kargo_instance_agent_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_kargo_instance_agent_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents/{id}`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_kargo_instance_agent_1(organization_id: str, workspace_id: str, instance_id: str, id_: str, body: AkuityKargoV1UpdateKargoInstanceAgentRequest | AkuityKargoV1UpdateKargoInstanceAgentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1UpdateKargoInstanceAgentResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1UpdateKargoInstanceAgentResponse, KargoServiceUpdateKargoInstanceAgent1ErrorBody]`
- **Error**: `KargoServiceUpdateKargoInstanceAgent1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateKargoInstanceAgentRequest` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agent_request.py` |
| `AkuityKargoV1UpdateKargoInstanceAgentRequestDict` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agent_request.py` |
| `AkuityKargoV1UpdateKargoInstanceAgentResponse` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agent_response.py` |
| `KargoServiceUpdateKargoInstanceAgent1ErrorBody` | `akuity/errors/kargo_service_update_kargo_instance_agent1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_kargo_instance_agents

- **Route**: `PUT /api/v1/orgs/{organization_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_kargo_instance_agents(organization_id: str, instance_id: str, body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceUpdateKargoInstanceAgentsErrorBody]`
- **Error**: `KargoServiceUpdateKargoInstanceAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateKargoInstanceAgentsRequest` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agents_request.py` |
| `AkuityKargoV1UpdateKargoInstanceAgentsRequestDict` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agents_request.py` |
| `KargoServiceUpdateKargoInstanceAgentsErrorBody` | `akuity/errors/kargo_service_update_kargo_instance_agents_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_kargo_instance_agents_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_kargo_instance_agents_1(organization_id: str, workspace_id: str, instance_id: str, body: AkuityKargoV1UpdateKargoInstanceAgentsRequest | AkuityKargoV1UpdateKargoInstanceAgentsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], KargoServiceUpdateKargoInstanceAgents1ErrorBody]`
- **Error**: `KargoServiceUpdateKargoInstanceAgents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateKargoInstanceAgentsRequest` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agents_request.py` |
| `AkuityKargoV1UpdateKargoInstanceAgentsRequestDict` | `akuity/models/akuity_kargo_v1_update_kargo_instance_agents_request.py` |
| `KargoServiceUpdateKargoInstanceAgents1ErrorBody` | `akuity/errors/kargo_service_update_kargo_instance_agents1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_kargo_instance_workspace

- **Route**: `PUT /api/v1/orgs/{organization_id}/kargo/instances/{id}/transfer`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_kargo_instance_workspace(organization_id: str, id_: str, body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `id_`, `body`
- **Params**: `organization_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1UpdateKargoInstanceWorkspaceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1UpdateKargoInstanceWorkspaceResponse, KargoServiceUpdateKargoInstanceWorkspaceErrorBody]`
- **Error**: `KargoServiceUpdateKargoInstanceWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateKargoInstanceWorkspaceRequest` | `akuity/models/akuity_kargo_v1_update_kargo_instance_workspace_request.py` |
| `AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict` | `akuity/models/akuity_kargo_v1_update_kargo_instance_workspace_request.py` |
| `AkuityKargoV1UpdateKargoInstanceWorkspaceResponse` | `akuity/models/akuity_kargo_v1_update_kargo_instance_workspace_response.py` |
| `KargoServiceUpdateKargoInstanceWorkspaceErrorBody` | `akuity/errors/kargo_service_update_kargo_instance_workspace_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_update_kargo_instance_workspace_1

- **Route**: `PUT /api/v1/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{id}/transfer`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_update_kargo_instance_workspace_1(organization_id: str, workspace_id: str, id_: str, body: AkuityKargoV1UpdateKargoInstanceWorkspaceRequest | AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `id_`, `body`
- **Params**: `organization_id` — path · `workspace_id` — path · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `AkuityKargoV1UpdateKargoInstanceWorkspaceResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1UpdateKargoInstanceWorkspaceResponse, KargoServiceUpdateKargoInstanceWorkspace1ErrorBody]`
- **Error**: `KargoServiceUpdateKargoInstanceWorkspace1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1UpdateKargoInstanceWorkspaceRequest` | `akuity/models/akuity_kargo_v1_update_kargo_instance_workspace_request.py` |
| `AkuityKargoV1UpdateKargoInstanceWorkspaceRequestDict` | `akuity/models/akuity_kargo_v1_update_kargo_instance_workspace_request.py` |
| `AkuityKargoV1UpdateKargoInstanceWorkspaceResponse` | `akuity/models/akuity_kargo_v1_update_kargo_instance_workspace_response.py` |
| `KargoServiceUpdateKargoInstanceWorkspace1ErrorBody` | `akuity/errors/kargo_service_update_kargo_instance_workspace1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_watch_kargo_instance_agents

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_watch_kargo_instance_agents(organization_id: str, instance_id: str, *, agent_id: str | None = None, min_agent_name: str | None = None, max_agent_name: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `instance_id`
- **Params**: `organization_id` — path · `instance_id` — path · `agent_id` — query `agentId` · `min_agent_name` — query `minAgentName` · `max_agent_name` — query `maxAgentName` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1WatchKargoInstanceAgentsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1WatchKargoInstanceAgentsResponse, KargoServiceWatchKargoInstanceAgentsErrorBody]`
- **Error**: `KargoServiceWatchKargoInstanceAgentsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1WatchKargoInstanceAgentsResponse` | `akuity/models/akuity_kargo_v1_watch_kargo_instance_agents_response.py` |
| `KargoServiceWatchKargoInstanceAgentsErrorBody` | `akuity/errors/kargo_service_watch_kargo_instance_agents_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_watch_kargo_instance_agents_1

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances/{instance_id}/agents`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_watch_kargo_instance_agents_1(organization_id: str, workspace_id: str, instance_id: str, *, agent_id: str | None = None, min_agent_name: str | None = None, max_agent_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`, `instance_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — path · `agent_id` — query `agentId` · `min_agent_name` — query `minAgentName` · `max_agent_name` — query `maxAgentName`
- **Returns (parsed)**: `AkuityKargoV1WatchKargoInstanceAgentsResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1WatchKargoInstanceAgentsResponse, KargoServiceWatchKargoInstanceAgents1ErrorBody]`
- **Error**: `KargoServiceWatchKargoInstanceAgents1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1WatchKargoInstanceAgentsResponse` | `akuity/models/akuity_kargo_v1_watch_kargo_instance_agents_response.py` |
| `KargoServiceWatchKargoInstanceAgents1ErrorBody` | `akuity/errors/kargo_service_watch_kargo_instance_agents1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_watch_kargo_instances

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/kargo/instances`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_watch_kargo_instances(organization_id: str, *, instance_id: str | None = None, workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`
- **Params**: `organization_id` — path · `instance_id` — query `instanceId` · `workspace_id` — query `workspaceId`
- **Returns (parsed)**: `AkuityKargoV1WatchKargoInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1WatchKargoInstancesResponse, KargoServiceWatchKargoInstancesErrorBody]`
- **Error**: `KargoServiceWatchKargoInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1WatchKargoInstancesResponse` | `akuity/models/akuity_kargo_v1_watch_kargo_instances_response.py` |
| `KargoServiceWatchKargoInstancesErrorBody` | `akuity/errors/kargo_service_watch_kargo_instances_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.kargo_service.kargo_service_watch_kargo_instances_1

- **Route**: `GET /api/v1/stream/orgs/{organization_id}/workspaces/{workspace_id}/kargo/instances`
- **Auth**: `basic_auth`
- **Signature**: `def kargo_service_watch_kargo_instances_1(organization_id: str, workspace_id: str, *, instance_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `organization_id`, `workspace_id`
- **Params**: `organization_id` — path · `workspace_id` — path · `instance_id` — query `instanceId`
- **Returns (parsed)**: `AkuityKargoV1WatchKargoInstancesResponse`
- **Returns (raw)**: `ApiResult[AkuityKargoV1WatchKargoInstancesResponse, KargoServiceWatchKargoInstances1ErrorBody]`
- **Error**: `KargoServiceWatchKargoInstances1ErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityKargoV1WatchKargoInstancesResponse` | `akuity/models/akuity_kargo_v1_watch_kargo_instances_response.py` |
| `KargoServiceWatchKargoInstances1ErrorBody` | `akuity/errors/kargo_service_watch_kargo_instances1_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

