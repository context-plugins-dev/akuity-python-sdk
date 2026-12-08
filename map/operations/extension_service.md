<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExtensionService — operations

Accessor: `client.extension_service` · Source: `akuity/apis/extension_service.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.extension_service.extension_service_get_extension_settings

- **Route**: `GET /ext-api/v1/kargo/extensions/settings`
- **Auth**: `basic_auth`
- **Signature**: `def extension_service_get_extension_settings(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `AkuityExtensionV1GetExtensionSettingsResponse`
- **Returns (raw)**: `ApiResult[AkuityExtensionV1GetExtensionSettingsResponse, ExtensionServiceGetExtensionSettingsErrorBody]`
- **Error**: `ExtensionServiceGetExtensionSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityExtensionV1GetExtensionSettingsResponse` | `akuity/models/akuity_extension_v1_get_extension_settings_response.py` |
| `ExtensionServiceGetExtensionSettingsErrorBody` | `akuity/errors/extension_service_get_extension_settings_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.extension_service.extension_service_get_kargo_analysis_logs

- **Route**: `GET /ext-api/v1/kargo/extensions/logs/{project_name}/{analysis_run}/{shard}/{job_namespace}/{job_name}/{container_name}`
- **Auth**: `basic_auth`
- **Signature**: `def extension_service_get_kargo_analysis_logs(project_name: str, analysis_run: str, shard: str, job_namespace: str, job_name: str, container_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `project_name`, `analysis_run`, `shard`, `job_namespace`, `job_name`, `container_name`
- **Params**: `project_name` — path · `analysis_run` — path · `shard` — path · `job_namespace` — path · `job_name` — path · `container_name` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ExtensionServiceGetKargoAnalysisLogsErrorBody]`
- **Error**: `ExtensionServiceGetKargoAnalysisLogsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExtensionServiceGetKargoAnalysisLogsErrorBody` | `akuity/errors/extension_service_get_kargo_analysis_logs_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.extension_service.extension_service_get_sync_operations_events_for_application

- **Route**: `POST /ext-api/v1/argocd/extensions/sync-operations-events`
- **Auth**: `basic_auth`
- **Signature**: `def extension_service_get_sync_operations_events_for_application(body: AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest | AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse`
- **Returns (raw)**: `ApiResult[AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse, ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody]`
- **Error**: `ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityExtensionV1GetSyncOperationsEventsForApplicationRequest` | `akuity/models/akuity_extension_v1_get_sync_operations_events_for_application_request.py` |
| `AkuityExtensionV1GetSyncOperationsEventsForApplicationRequestDict` | `akuity/models/akuity_extension_v1_get_sync_operations_events_for_application_request.py` |
| `AkuityExtensionV1GetSyncOperationsEventsForApplicationResponse` | `akuity/models/akuity_extension_v1_get_sync_operations_events_for_application_response.py` |
| `ExtensionServiceGetSyncOperationsEventsForApplicationErrorBody` | `akuity/errors/extension_service_get_sync_operations_events_for_application_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.extension_service.extension_service_get_sync_operations_stats_for_application

- **Route**: `POST /ext-api/v1/argocd/extensions/sync-operations-stats`
- **Auth**: `basic_auth`
- **Signature**: `def extension_service_get_sync_operations_stats_for_application(body: AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest | AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse`
- **Returns (raw)**: `ApiResult[AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse, ExtensionServiceGetSyncOperationsStatsForApplicationErrorBody]`
- **Error**: `ExtensionServiceGetSyncOperationsStatsForApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityExtensionV1GetSyncOperationsStatsForApplicationRequest` | `akuity/models/akuity_extension_v1_get_sync_operations_stats_for_application_request.py` |
| `AkuityExtensionV1GetSyncOperationsStatsForApplicationRequestDict` | `akuity/models/akuity_extension_v1_get_sync_operations_stats_for_application_request.py` |
| `AkuityExtensionV1GetSyncOperationsStatsForApplicationResponse` | `akuity/models/akuity_extension_v1_get_sync_operations_stats_for_application_response.py` |
| `ExtensionServiceGetSyncOperationsStatsForApplicationErrorBody` | `akuity/errors/extension_service_get_sync_operations_stats_for_application_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.extension_service.extension_service_list_audit_record_for_application

- **Route**: `POST /ext-api/v1/argocd/extensions/audit-records`
- **Auth**: `basic_auth`
- **Signature**: `def extension_service_list_audit_record_for_application(body: AkuityExtensionV1ListAuditRecordForApplicationRequest | AkuityExtensionV1ListAuditRecordForApplicationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityExtensionV1ListAuditRecordForApplicationResponse`
- **Returns (raw)**: `ApiResult[AkuityExtensionV1ListAuditRecordForApplicationResponse, ExtensionServiceListAuditRecordForApplicationErrorBody]`
- **Error**: `ExtensionServiceListAuditRecordForApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityExtensionV1ListAuditRecordForApplicationRequest` | `akuity/models/akuity_extension_v1_list_audit_record_for_application_request.py` |
| `AkuityExtensionV1ListAuditRecordForApplicationRequestDict` | `akuity/models/akuity_extension_v1_list_audit_record_for_application_request.py` |
| `AkuityExtensionV1ListAuditRecordForApplicationResponse` | `akuity/models/akuity_extension_v1_list_audit_record_for_application_response.py` |
| `ExtensionServiceListAuditRecordForApplicationErrorBody` | `akuity/errors/extension_service_list_audit_record_for_application_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

### client.extension_service.extension_service_list_audit_record_for_kargo_projects

- **Route**: `POST /ext-api/v1/kargo/extensions/audit-records`
- **Auth**: `basic_auth`
- **Signature**: `def extension_service_list_audit_record_for_kargo_projects(body: AkuityExtensionV1ListAuditRecordForKargoProjectsRequest | AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AkuityExtensionV1ListAuditRecordForKargoProjectsResponse`
- **Returns (raw)**: `ApiResult[AkuityExtensionV1ListAuditRecordForKargoProjectsResponse, ExtensionServiceListAuditRecordForKargoProjectsErrorBody]`
- **Error**: `ExtensionServiceListAuditRecordForKargoProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `GoogleRpcStatus` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AkuityExtensionV1ListAuditRecordForKargoProjectsRequest` | `akuity/models/akuity_extension_v1_list_audit_record_for_kargo_projects_request.py` |
| `AkuityExtensionV1ListAuditRecordForKargoProjectsRequestDict` | `akuity/models/akuity_extension_v1_list_audit_record_for_kargo_projects_request.py` |
| `AkuityExtensionV1ListAuditRecordForKargoProjectsResponse` | `akuity/models/akuity_extension_v1_list_audit_record_for_kargo_projects_response.py` |
| `ExtensionServiceListAuditRecordForKargoProjectsErrorBody` | `akuity/errors/extension_service_list_audit_record_for_kargo_projects_error.py` |
| `GoogleRpcStatus` | `akuity/models/google_rpc_status.py` |

